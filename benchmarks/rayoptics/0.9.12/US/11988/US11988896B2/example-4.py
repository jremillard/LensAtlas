"""Camera lens, 7 elements, 6.11088 mm, f/1.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.868, 0.035, -0.191, 0.793, -2.061, 3.612, -4.449, 3.944, -2.546, 1.197),
    2: (21.06, -0.005, -0.195, 1.056, -3.215, 6.47, -9.065, 9.071, -6.562, 3.434),
    3: (17.042, -0.029, -0.061, 0.414, -1.194, 2.246, -2.997, 2.967, -2.253, 1.338),
    4: (3.395, -0.027, 0.18, -1.398, 7.159, -23.97, 55.132, -89.942, 105.829, -90.164),
    5: (-94.609, -0.032, 0.356, -3.301, 18.1, -64.583, 157.989, -273.03, 338.436, -301.875),
    6: (-37.791, 0.001, -0.183, 0.908, -2.878, 6.108, -8.931, 9.054, -6.259, 2.774),
    7: (88.203, -0.096, 0.372, -1.951, 6.419, -14.255, 22.265, -25.088, 20.664, -12.467),
    8: (91.88, -0.051, 0.031, -0.11, 0.262, -0.426, 0.488, -0.401, 0.239, -0.103),
    9: (12.735, -0.046, 0.029, -0.009, -0.002, 0.003, -0.001, 0.0, 0.0, 0.0),
    10: (-90.69, -0.055, -0.004, 0.038, -0.039, 0.024, -0.01, 0.003, -0.001, 0.0),
    11: (-6.353, -0.003, -0.01, 0.006, -0.002, 0.001, 0.0, 0.0, 0.0, 0.0),
    12: (19.379, 0.036, -0.02, 0.004, 0.001, -0.001, 0.0, 0.0, 0.0, 0.0),
    13: (-6.859, -0.088, 0.032, -0.008, 0.002, -0.001, 0.0, 0.0, 0.0, 0.0),
    14: (-13.357, -0.042, 0.009, 0.0, -0.001, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.31998, 0.967215, 1.5459),  # 1
    (9.1314, 0.0696496, None),
    (6.81342, 0.3, 1.6776),
    (3.80661, 0.350527, None),
    (61.427, 0.393632, 1.6187),  # 5
    (-42.9241, 0.298373, None),
    (45.9659, 0.3, 1.6776),
    (18.8282, 0.616003, None),
    (12.2025, 0.449959, 1.5704),
    (6.04715, 0.324875, None),  # 10
    (2.6353, 0.777272, 1.5459),
    (22.4437, 0.752502, None),
    (-25.4299, 0.5, 1.5361),
    (2.80931, 0.339027, None),
    (0.0, 0.21, 1.5183),  # 15
    (0.0, 0.550965, None),  # 16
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
