"""Wide-angle lens, 5 elements, 2.87 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.519, -0.065026, 1.3504, -14.003, 87.648, -342.54, 842.27, -1266.7, 1064.4, -383.61),
    2: (-61.4684, 0.20552, -0.38805, -1.6046, 25.674, -152.32, 496.82, -936.19, 950.31, -404.22),
    3: (40.9338, -0.19953, -0.35357, 1.0058, 6.0384, -74.877, 302.82, -633.77, 685.69, -308.09),
    4: (-68.5531, 0.062592, -2.3416, 11.447, -31.261, 50.602, -45.223, 16.551, 2.9945, -2.9041),
    5: (34.4387, 0.21163, -2.8454, 12.861, -34.733, 59.786, -65.301, 43.754, -16.409, 2.6394),
    6: (0.8097, 0.068961, -0.51854, -0.030846, 1.5295, -2.2853, 1.4115, -0.31745, 0.0, 0.0),
    7: (9.4303, 0.18042, -0.26511, -1.2392, 3.7514, -4.5304, 3.0407, -1.1892, 0.25189, -0.021987),
    8: (-3.6628, 0.013044, 0.076387, -0.65353, 1.2143, -0.98358, 0.42097, -0.09864, 0.011734, -0.00052997),
    9: (-0.0722, 0.2452, -0.93274, 1.6726, -1.7488, 1.1306, -0.45208, 0.10899, -0.014568, 0.00083289),
    10: (-2.4924, -0.27573, 0.23908, -0.14593, 0.062035, -0.018739, 0.0039817, -0.00056508, 4.7647e-05, -1.7854e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.4074, 0.3848, 1.55),  # 1
    (3.4189, 0.3474, None),
    (-6.3527, 0.24, 1.67),
    (11.3167, 0.03, None),
    (10.592, 0.71178, 1.55),  # 5
    (-2.6597, 0.1614, None),
    (-4.5714, 0.4785, 1.55),
    (-0.951, 0.4031, None),
    (-1.8132, 0.3291, 1.55),
    (1.4593, 0.3857, None),  # 10
    (0.0, 0.11, 1.52),
    (0.0, 0.3512, None),  # 12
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
