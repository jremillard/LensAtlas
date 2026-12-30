"""Miniature camera lens, 6 elements, 1.046 mm, f/2.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.052  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.0034492, -0.00049967, 5.9441e-05),
    4: (-0.15016, -0.024309, 0.021443, -0.013395),
    5: (0.0, -0.043367, -0.023174, 0.011021),
    6: (0.0, 0.021075, 0.00018801, 0.0024021),
    8: (0.0, 0.022758, 0.035892, -0.057876),
    9: (0.0, 0.065, -0.08375, 0.029893),
    10: (0.0, -0.11017, -0.095259, 0.058441),
    11: (0.0, -0.16209, 0.024568, -0.016469),
    12: (0.0, -0.029273, -0.017963, 0.0060867),
    13: (0.0, 0.05042, -0.01285, 0.020452),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.296, 1.3, 1.589),  # 1
    (3.5, 1.852, None),
    (50.211, 0.56, 1.544),
    (1.425, 1.219, None),
    (-3.306, 1.6, 1.64),  # 5
    (-1.856, 0.301, None),
    (0.0, 0.1, None),
    (3.277, 1.235, 1.544),
    (-1.364, 0.045, None),
    (-2.021, 0.48, 1.64),  # 10
    (1.483, 0.04, None),
    (1.994, 1.455, 1.544),
    (-1.702, 0.745, None),
    (0.0, 1.0, 1.5168),
    (0.0, 0.504, None),  # 15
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
