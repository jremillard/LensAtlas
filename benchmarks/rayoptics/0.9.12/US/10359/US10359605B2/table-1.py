"""Miniature camera lens, 7 elements, 4.008 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.78303, -0.02244, -0.010515, 0.0077985, 0.0062011, -0.0070352, 0.0031292, 0.0),
    2: (-1.6902, -0.013113, -0.0019052, 0.0023629, 0.0020662, -0.002015, 0.0014137, 0.0),
    3: (-6.435, -0.016181, -0.018356, -0.017784, -0.0062105, 0.0021401, -0.007943, 0.0),
    4: (0.0, -0.059085, -0.023987, -0.0082463, -0.0027251, 0.00014593, -0.0024321, 5.7229e-05),
    5: (0.0, -0.0027434, 0.0085838, 0.0031393, -0.0043964, 0.00052871, 0.00043867, -0.00020591),
    6: (0.0, 0.00025453, 0.013706, 0.0049248, -0.0010877, -0.0034965, 0.00061073, -0.00031389),
    7: (2.0577, -0.10944, -0.01366, -0.011602, 0.0058718, 0.0061076, 0.0010665, -0.0020581),
    8: (9.1115, -0.069886, -0.0070558, -9.7255e-05, -0.00082961, -0.00015707, 0.0, 0.0),
    9: (-4.5641, 0.0029216, 0.016732, -0.0076534, -0.00021926, 0.00036808, 0.0, 0.0),
    10: (-3.048, -0.068164, 0.018906, -0.00174, 0.00061307, 0.0, 0.0, 0.0),
    11: (8.8711, -0.022309, 0.0014779, 8.3836e-05, -9.8611e-06, 0.0, 0.0, 0.0),
    12: (-0.71305, -0.0014111, -5.48e-05, -2.0802e-05, -4.5979e-06, 0.0, 0.0, 0.0),
    13: (-0.98577, -0.0003101, -0.00024214, -1.203e-05, 1.8472e-06, 0.0, 0.0, 0.0),
    14: (-5.1612, -0.0091666, 0.0020329, -0.00020739, 7.6381e-06, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.746, 0.18, 1.6713),  # 1
    (2.294, 0.128, None),
    (3.517, 0.467, 1.5445),
    (160.702, 0.08, None),
    (1.939, 0.304, 1.7225),  # 5
    (2.141, 0.448, None),
    (7.316, 0.524, 1.6713),
    (4.674, 0.351, None),
    (-9.097, 1.049, 1.5352),
    (-1.056, 0.02, None),  # 10
    (7.576, 0.224, 1.5352),
    (4.455, 0.1, None),
    (4.066, 0.603, 1.5352),
    (1.17, 1.154, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.62, None),  # 16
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
