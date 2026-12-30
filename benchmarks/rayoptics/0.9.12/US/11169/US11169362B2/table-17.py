"""Miniature camera lens, 7 elements, 3.99 mm, f/1.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.5287, -0.029879, 0.011638, -0.081609, 0.15796, -0.19806, 0.15333, -0.069499, 0.016981, -0.0017373),
    2: (-8.0272, 0.050252, -0.33824, 0.45984, -0.28824, 0.039978, 0.070726, -0.053591, 0.016134, -0.0018702),
    3: (-1.5447, -0.084367, -0.0027909, -0.1118, 0.55157, -0.85441, 0.72852, -0.37005, 0.10534, -0.013009),
    4: (12.3128, -0.072065, 0.13849, -0.18578, 0.13689, -0.033113, -0.015509, 0.010407, -0.0018602, 3.1829e-05),
    5: (3.4298, -0.13709, 0.18255, -0.18603, 0.15184, -0.1269, 0.13225, -0.1007, 0.039335, -0.0059472),
    6: (-0.4491, -0.04437, -0.0035029, 0.27184, -0.66744, 0.94673, -0.83373, 0.46174, -0.14746, 0.021881),
    7: (-88.0317, -0.066487, 0.12338, -0.56003, 1.4579, -2.5752, 3.0124, -2.2132, 0.9221, -0.1644),
    8: (-49.4927, -0.15149, 0.17065, -0.69053, 2.3235, -5.0005, 6.1163, -4.1774, 1.4936, -0.21814),
    9: (29.6672, -0.20806, 0.28381, -1.0113, 3.1279, -6.0281, 6.6723, -4.1647, 1.3645, -0.1826),
    10: (89.7413, -0.11448, -0.053816, 0.11643, 0.11082, -0.48469, 0.5572, -0.31461, 0.089532, -0.010243),
    11: (47.712, 0.011556, -0.17534, 0.1402, -0.044589, -0.015847, 0.013469, -0.0022079, 0.0, 0.0),
    12: (-5.9374, 0.084619, -0.21635, 0.17791, -0.1049, 0.057918, -0.023469, 0.0056958, -0.00073226, 3.8455e-05),
    13: (-1.5642, -0.097517, -0.15386, 0.20407, -0.093814, 0.022261, -0.0028077, 0.00014886, 2.6646e-06, -4.5491e-07),
    14: (-6.1366, -0.2033, 0.13596, -0.071613, 0.030778, -0.010033, 0.0022435, -0.00031769, 2.547e-05, -8.7539e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9834, 0.3813, 1.54),  # 1
    (1.6161, 0.0333, None),
    (1.4919, 0.7831, 1.55),
    (15.2898, 0.025, None),
    (3.9176, 0.22, 1.67),  # 5
    (2.5576, 0.3417, None),
    (27.9243, 0.4388, 1.55),
    (13.0848, 0.0632, None),
    (10.0142, 0.3298, 1.67),
    (14.4368, 0.2103, None),  # 10
    (14.3484, 0.6193, 1.55),
    (-1.753, 0.3131, None),
    (-2.7767, 0.3, 1.54),
    (2.0242, 0.5818, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.1403, None),  # 16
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
