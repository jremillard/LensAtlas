"""Infrared lens, 4 elements, 3.03 mm, f/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0811, 0.0023362, -0.00012134, 2.503e-06, -2.4976e-08, 7.9173e-11, -5.4554e-13, 1.6517e-14),
    2: (-0.6338, 0.0043314, 0.00017707, -4.2477e-05, 2.1039e-06, -4.3143e-08, -7.1926e-11, -1.9559e-11),
    3: (-0.3649, -0.0017167, -4.8984e-05, -5.4706e-06, 2.5763e-08, -6.0404e-09, -6.6963e-11, 4.28e-11),
    4: (-0.4237, -0.00017078, -7.2242e-06, -3.5677e-07, 3.4687e-08, -6.5824e-10, -8.8487e-12, 2.066e-13),
    10: (164.1206, -0.0044378, -2.3426e-05, -2.2179e-05, 1.7702e-06, 4.3139e-09, 3.021e-10, -8.5061e-11),
    11: (-5.7634, -0.0015712, -0.00015702, 1.1127e-05, -2.2575e-07, 1.8733e-08, -4.5588e-10, 3.6891e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.3542, 1.5, 1.5222),  # 1
    (3.1964, 6.3628, None),
    (-5.7885, 4.575, 1.5222),
    (-5.449, 0.0919, None),
    (0.0, 0.0832, None),  # 5
    (0.0, 0.7, 1.5098),
    (0.0, 0.1264, None),
    (7.1267, 3.6, 1.7915),
    (-145.1524, 3.1342, None),
    (-49.795, 1.85, 1.5695),  # 10
    (-5.7482, 0.9399, None),
    (0.0, 0.75, 1.5098),
    (0.0, 1.19, None),  # 13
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
