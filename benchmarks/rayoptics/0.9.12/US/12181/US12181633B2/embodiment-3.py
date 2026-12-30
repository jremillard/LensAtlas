"""Wide-angle lens, 4 elements, 1.56 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.077  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.41192, -0.53758, 1.0283, -1.5362, 1.6925, -1.2878, 0.63674, -0.15355, 0.0),
    2: (0.0, 0.78928, -2.9304, 17.245, -66.615, 155.67, -208.0, 144.0, -39.965, 0.0),
    3: (0.0, -0.5137, 2.798, -74.991, 742.94, -3796.8, 7445.2, 0.0, 0.0, 0.0),
    4: (7.2761, -0.1937, -5.7271, 73.29, -635.24, 3517.9, -12566.0, 27870.0, -34871.0, 18733.0),
    5: (-13.7743, 0.39905, -2.4635, 12.078, -42.185, 93.083, -125.04, 93.921, -32.958, 3.0751),
    6: (-1.0, 1.1624, -5.8005, 21.902, -49.868, 65.754, -45.221, 8.0043, 7.3309, -3.128),
    7: (0.0, -0.16978, -4.6862, 20.467, -50.846, 76.778, -69.281, 34.097, -6.9909, 0.0),
    8: (-1.632, -1.1833, 2.1614, -3.0419, 3.0042, -1.9902, 0.83823, -0.20493, 0.023778, -0.00062),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-14.3474, 0.3635, 1.54),  # 1
    (15.9618, 0.5871, None),
    (-89.323, 0.4904, 1.55),
    (-2.0986, 0.2774, None),
    (3.466, 0.67, 1.55),  # 5
    (-0.9269, 0.02, None),
    (1.5788, 0.3956, 1.67),
    (0.628, 0.2603, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4758, None),  # 10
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
