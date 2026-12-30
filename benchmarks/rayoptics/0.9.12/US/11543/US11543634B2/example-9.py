"""Miniature camera lens, 7 elements, 6.24 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.001, -0.002378, -0.0030626, 0.0060259, -0.0099209, 0.0095054, -0.0057222, 0.0020818, -0.00042233, 3.6315e-05),
    3: (-2.1746, -0.023665, 0.046679, -0.052179, 0.051971, -0.040171, 0.021191, -0.0070573, 0.0013351, -0.00010909),
    4: (99.0, -0.041236, 0.060842, -0.087589, 0.11077, -0.095365, 0.052914, -0.0183, 0.0036203, -0.00031586),
    5: (0.0281, -0.1686, 0.21047, -0.45099, 0.6663, -0.57326, 0.28051, -0.070329, 0.0056586, 0.00047149),
    6: (-0.0366, -0.17877, 0.17472, -0.32405, 0.36709, -0.064141, -0.26367, 0.26877, -0.10669, 0.015753),
    7: (-0.7799, -0.009181, 0.036278, -0.072958, 0.3527, -0.75869, 1.0875, -0.99527, 0.50938, -0.10861),
    8: (-3.1087, -0.023698, 0.061922, 0.065386, -0.21477, 0.40851, -0.46729, 0.30678, -0.10297, 0.013328),
    9: (-0.626, -0.047139, 0.097875, -0.12533, 0.33497, -0.66933, 0.85649, -0.66608, 0.28495, -0.049471),
    10: (-52.1795, -0.10126, -0.061613, 0.36751, -1.3489, 2.8807, -3.8153, 3.0663, -1.3792, 0.26678),
    11: (52.2667, -0.10093, 0.02712, -0.019397, -0.07468, 0.23012, -0.30869, 0.22562, -0.088416, 0.014714),
    12: (-92.1294, -0.10676, -0.0090105, -0.029462, 0.041701, -0.04501, 0.04032, -0.020429, 0.0051323, -0.000502),
    13: (-92.539, -0.10466, 0.0071102, 0.003511, -0.024605, 0.026694, -0.011268, 0.0021674, -0.00016841, 1.8728e-06),
    14: (2.5925, -0.26433, 0.33476, -0.27596, 0.15804, -0.062338, 0.016644, -0.0028666, 0.00028659, -1.2599e-05),
    15: (45.6807, -0.25439, 0.25734, -0.19939, 0.11334, -0.045817, 0.012518, -0.0021764, 0.00021648, -9.3287e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.8581, None),  # 1
    (1.8971, 1.2407, 1.55),
    (-11.098, 0.03, None),
    (54.6785, 0.24, 1.67),
    (2.457, 0.0428, None),  # 5
    (1.9958, 0.2705, 1.65),
    (2.4931, 0.3459, None),
    (8.6424, 0.24, 1.55),
    (3.4846, 0.5346, None),
    (41.7658, 0.3656, 1.67),  # 10
    (-16.4405, 0.6852, None),
    (4.3764, 0.2521, 1.55),
    (3.8994, 0.476, None),
    (-5.7144, 0.4759, 1.54),
    (20.2132, 0.3923, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.2984, None),  # 17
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
