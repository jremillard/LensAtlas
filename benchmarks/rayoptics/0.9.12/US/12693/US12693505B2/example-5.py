"""Wide-angle lens, 6 elements, 1.97 mm, f/2.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24
    1: (6.9771, 0.010307, -0.00056251, -0.00074402, 0.0002054, -1.7877e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-0.82527, 0.066708, 0.030455, -0.018078, 0.024164, -0.020891, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-118.22, -0.13834, -0.10398, 0.58958, -3.3696, 9.9065, -16.345, 15.802, -8.2724, 1.7867, 0.00020323, 9.9328e-05),
    4: (47.322, -0.055217, -0.89076, 9.537, -60.513, 250.07, -649.6, 1026.2, -899.96, 337.32, 0.0034383, 0.0052017),
    6: (-12.177, 0.072808, -1.0244, 7.8635, -40.549, 135.73, -286.18, 366.77, -260.36, 78.643, -0.0011209, -0.018379),
    7: (-0.31327, 0.052181, -0.57234, -2.636, 27.535, -114.8, 280.91, -412.09, 334.22, -114.89, -0.0045774, -0.0077538),
    8: (-170.63, 0.12958, -1.2929, 3.2836, -8.1347, 18.291, -28.312, 24.444, -8.449, -0.33291, 0.0, 0.0),
    9: (-13.125, -0.020274, 0.35778, -1.761, 4.072, -4.7979, 2.2147, 0.86584, -1.3288, 0.39684, 0.0, 0.0),
    10: (-8.0578, -0.16717, 0.43432, -0.7683, 1.0024, -0.85255, 0.44774, -0.13601, 0.02084, -0.0010902, 0.0, 0.0),
    11: (1.0081, -0.044042, -0.0077503, 0.075212, -0.19087, 0.32021, -0.33636, 0.21521, -0.074719, 0.010705, 0.0, 0.0),
    12: (-99.9, -0.4663, 0.66447, -1.131, 1.5208, -1.4042, 0.84487, -0.31135, 0.063186, -0.0053771, 0.0, 0.0),
    13: (-44.653, -0.10937, 0.053243, -0.021218, 0.011224, -0.0071622, 0.0031955, -0.00081633, 0.00010791, -5.7492e-06, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.746, 0.616, 1.81),  # 1
    (1.374, 0.931, None),
    (131.572, 0.775, 1.64),
    (-6.058, 0.134, None),
    (0.0, -0.011, None),  # 5
    (3.199, 0.669, 1.54),
    (-1.948, 0.073, None),
    (4.262, 0.332, 1.67),
    (1.645, 0.196, None),
    (2.148, 1.159, 1.54),  # 10
    (-2.774, 0.756, None),
    (-3.902, 0.45, 1.66),
    (3.168, 0.215, None),
    (0.0, 0.3, 1.52),
    (0.0, 0.4, None),  # 15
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
