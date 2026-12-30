"""Wide-angle camera lens without ghost images, f/2.2, example 13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.069  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00303, -0.000179, 3.111e-06),
    4: (0.0, 0.00112, -0.000383, 0.0),
    8: (0.0, -0.000998, 0.000619, 0.0),
    10: (0.0, 0.00801, 0.00214, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.484, 1.0, 1.73),  # 1
    (4.276, 3.5, None),
    (-10.009, 1.0, 1.534),
    (4.029, 1.618, None),
    (0.0, 2.5, 1.847),  # 5
    (-7.86, 5.087, None),
    (0.0, 1.093, None),
    (3.06, 2.21, 1.535),
    (-2.3, 1.816, 1.633),
    (-4.342, 2.8, None),  # 10
    (0.0, 0.4, 1.516),
    (0.0, 0.127, None),  # 12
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
