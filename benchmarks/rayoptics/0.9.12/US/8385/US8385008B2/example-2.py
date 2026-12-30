"""Wide-angle lens, 7 elements, 0.89 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.045  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-50.0, 0.0189598, -0.000676222, -2.63523e-05, 3.17227e-05),
    6: (-10.0864, 0.000251495, 0.00331961, -0.00105598, 0.000196781),
    7: (0.750423, 0.00169123, 0.00271617, -0.000300081, 0.000106273),
    8: (-0.524959, 0.00173493, 0.00289335, -0.000840675, 0.000119946),
    10: (0.0929473, 0.0197014, -0.0406788, 0.100646, -0.224553),
    11: (-1.65332, 0.167417, -0.265303, -0.0325895, 0.0434582),
    12: (-15.3641, -0.193452, 0.111435, -0.22106, 0.213943),
    13: (2.33459, -0.123876, 0.140265, 0.0738231, -0.0725735),
    14: (49.3451, 0.312734, 0.00558464, -0.0606858, 0.0242413),
    15: (-4.343, 0.328044, 0.137213, -0.0751222, 0.0109873),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.8242, 0.8, 1.804),  # 1
    (2.9164, 2.02, None),
    (26.4861, 0.8, 1.729),
    (2.7935, 0.9, None),
    (-6.9034, 1.94, 1.632),  # 5
    (-3.5647, 0.419, None),
    (-4.0337, 2.0, 1.544),
    (-3.1798, 2.079, None),
    (0.0, 0.1, None),
    (2.0895, 0.771, 1.544),  # 10
    (-1.50586, 0.1, None),
    (-2.07789, 0.45, 1.632),
    (4.1964, 0.1, None),
    (15.2422, 0.479, 1.544),
    (-3.6283, 0.5, None),  # 15
    (0.0, 0.3, 1.517),
    (0.0, 0.5, None),
    (0.0, 0.4, 1.517),
    (0.0, 0.316, None),  # 19
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
