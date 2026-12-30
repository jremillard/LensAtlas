"""Camera lens, 5 elements, 17.7437 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.88  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.77, -0.000668, -1.379e-05, -1.398e-07, 1.978e-09, -2.577e-10),
    2: (0.183, -0.0008815, -2.417e-05, -2.973e-07, -1.952e-09, -4.688e-10),
    9: (74.0, -0.0003081, -3.108e-05, 3.371e-06, -2.901e-07, 4.934e-09),
    10: (81.0, -0.0006605, 5.536e-07, -2.451e-07, -8.397e-10, 1.329e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.8543, 2.3477, 1.53),  # 1
    (5.9486, 1.8768, None),
    (0.0, 4.3284, None),
    (40.3726, 2.9876, 1.62),
    (-12.8365, 0.1, None),  # 5
    (9.3882, 3.9289, 1.59),
    (-34.6819, 3.5539, 1.74),
    (6.4194, 2.3106, None),
    (93.1278, 4.9932, 1.69),
    (-71.3614, 0.5759, None),  # 10
    (0.0, 1.05, 1.52),
    (0.0, 1.6321, None),  # 12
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
