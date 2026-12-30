"""Miniature camera lens, 6 elements, 4.697 mm, f/1.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-1.359, 0.025, 0.011, -0.018, 0.026, -0.029, 0.02, -0.008, 0.001),
    2: (-45.775, -0.083, 0.135, -0.196, 0.256, -0.252, 0.157, -0.055, 0.008),
    3: (22.884, -0.163, 0.249, -0.241, 0.227, -0.222, 0.172, -0.077, 0.014),
    4: (5.025, -0.104, 0.223, -0.316, 0.478, -0.576, 0.451, -0.193, 0.036),
    5: (-99.0, -0.091, -0.029, 0.27, -0.904, 1.504, -1.384, 0.664, -0.127),
    6: (-9.479, -0.112, 0.03, 0.099, -0.404, 0.616, -0.491, 0.202, -0.033),
    7: (-27.514, -0.093, 0.091, -0.097, 0.08, -0.045, 0.015, -0.003, 0.0),
    8: (-21.909, -0.076, 0.019, -0.007, 0.006, -0.005, 0.002, 0.0, 0.0),
    9: (-25.621, 0.019, -0.018, 0.004, 0.001, -0.002, 0.001, 0.0, 0.0),
    10: (-1.483, 0.074, -0.031, 0.02, -0.012, 0.004, -0.001, 0.0, 0.0),
    11: (-7.623, -0.065, 0.001, 0.011, -0.004, 0.001, 0.0, 0.0, 0.0),
    12: (-1.44, -0.071, 0.019, -0.004, 0.001, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8, 0.737, 1.546),  # 1
    (6.12, 0.1, None),
    (6.526, 0.259, 1.68),
    (3.411, 0.392, None),
    (7.959, 0.294, 1.546),  # 5
    (9.272, 0.494, None),
    (3.23, 0.319, 1.621),
    (2.452, 0.331, None),
    (3.889, 0.621, 1.546),
    (-3.078, 0.622, None),  # 10
    (-2.408, 0.36, 1.546),
    (4.481, 0.528, None),
    (0.0, 0.11, 1.518),
    (0.0, 0.231, None),  # 14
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
