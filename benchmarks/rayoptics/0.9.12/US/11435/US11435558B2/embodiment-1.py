"""Miniature camera lens, 7 elements, 4.847 mm, f/1.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.47175, -0.0094359, -0.0035277, -0.00023278, 0.00096814, -0.00073397, 0.00020377, -2.5952e-05),
    2: (-19.888, -0.030581, 0.035452, -0.01892, 0.0055364, -0.0014929, 0.0003429, -4.1266e-05),
    3: (1.8233, -0.079223, 0.067901, -0.030384, 0.01131, -0.004875, 0.0011386, -0.00017562),
    4: (5.0448, 0.0047013, -0.025277, 0.064895, -0.099168, 0.075994, -0.030964, 0.005018),
    5: (332.42, -0.073924, 0.066679, -0.16278, 0.1809, -0.11288, 0.039737, -0.005924),
    6: (-97.28, -0.054972, 0.10181, -0.19639, 0.18292, -0.099149, 0.031843, -0.0042345),
    7: (-926.19, -0.055992, 0.096997, -0.11214, 0.067196, -0.019258, 0.0021097, -3.7081e-05),
    8: (-386.66, -0.068748, 0.043702, -0.029184, 0.011333, 0.00049147, -0.0016253, 0.00029652),
    9: (-248.84, -0.0061883, -0.014209, 0.03872, -0.042074, 0.018836, -0.003903, 0.00031879),
    10: (-76.195, -0.096967, 0.056138, 0.01515, -0.032593, 0.014372, -0.0026904, 0.00018732),
    11: (-12.502, 0.024478, -0.10413, 0.090524, -0.041243, 0.0098102, -0.0011598, 5.4859e-05),
    12: (-421.64, 0.079756, -0.12743, 0.075812, -0.025282, 0.0047355, -0.00045784, 1.7806e-05),
    13: (-18.464, -0.14821, 0.047179, -0.0050385, -0.00018194, 8.6959e-05, -7.0338e-06, 1.8681e-07),
    14: (-7.396, -0.089209, 0.034849, -0.0083005, 0.0011666, -9.6579e-05, 4.4002e-06, -8.6294e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.502, 0.805, 1.7893),  # 1
    (3.767, 0.048, None),
    (3.106, 0.353, 1.5468),
    (4.171, 0.561, None),
    (27.001, 0.329, 1.6667),  # 5
    (7.101, 0.11, None),
    (195.344, 0.341, 1.6555),
    (14.464, 0.09, None),
    (3.679, 0.37, 1.8066),
    (2.407, 0.06, None),  # 10
    (2.383, 0.45, 1.5462),
    (7.833, 0.075, None),
    (2.085, 0.875, 1.5363),
    (2.554, 0.535, None),
    (0.0, 0.21, 1.5183),  # 15
    (0.0, 0.856, None),  # 16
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
