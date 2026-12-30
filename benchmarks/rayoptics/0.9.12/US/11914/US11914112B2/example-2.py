"""Miniature camera lens, 6 elements, 4.7 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    2: (-0.9580707, -0.007200435, 0.01152181, -0.06548781, 0.1078279, -0.1031794, 0.05352817, -0.01391757, 0.001427651),
    3: (-19.09178, 0.02659394, -0.1294839, 0.1186074, -0.07019291, 0.03174137, -0.008775957, 0.001113891, -3.726743e-05),
    4: (-13.65274, 0.03034051, -0.099054954, 0.09345235, -0.05912249, 0.05038425, -0.02933541, 0.008331981, -0.0009333881),
    5: (0.0, -0.05800264, 0.09677413, -0.1269774, 0.08203502, -0.02374724, 0.001564758, 0.0004244397, -4.368357e-05),
    6: (0.0, -0.05518434, 0.1498392, -0.1565356, 0.04369018, 0.03195554, -0.02455459, 0.005564787, -0.0003112535),
    7: (0.2105741, -0.02817836, 0.1366848, -0.2451886, 0.3568439, -0.3977382, 0.2888818, -0.1156603, 0.01954657),
    8: (0.03161382, -0.09753322, 0.06960057, -0.128626, 0.1523507, -0.1061331, 0.03671528, -0.005008132, 0.0),
    9: (-0.0923178, -0.08011058, 0.0353951, -0.06895453, 0.06544926, -0.03211871, 0.006270797, 0.0, 0.0),
    10: (3.426384, -0.02058606, 0.09769552, -0.1249977, 0.05410417, -0.004244888, -0.003649255, 0.0008085585, 0.0),
    11: (-7.236685, -0.009063188, 0.121527, -0.2025406, 0.1338222, -0.04455736, 0.007504716, -0.0005111007, 0.0),
    12: (0.0, 0.07061786, -0.04643905, -0.0457853, 0.04376388, -0.0150448, 0.002448059, -0.0001567757, 0.0),
    13: (0.0, 0.0685764, -0.07870465, 0.02562325, -0.003921524, 0.0002827886, -7.171536e-06, 0.0, 0.0),
    14: (4.150653, -0.1389258, 0.0270187, 0.003247314, -0.001828925, 0.0002687084, -1.776931e-05, 4.526186e-07, 0.0),
    15: (-8.334059, -0.08095648, 0.02585246, -0.005743295, 0.0009456667, -0.0001152405, 8.421342e-06, -2.558774e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.3524, None),  # 1
    (2.0674, 0.5045, 1.544),
    (2.9374, 0.113, None),
    (2.8071, 0.7373, 1.544),
    (-52.664, 0.03, None),  # 5
    (-60.9003, 0.22, 1.661),
    (5.0627, 0.4047, None),
    (5.2832, 0.3179, 1.661),
    (7.1213, 0.4798, None),
    (-8.2952, 0.4207, 1.535),  # 10
    (-2.4892, 0.0418, None),
    (0.0, 0.45, 1.661),
    (0.0, 0.3023, None),
    (19.1625, 0.5019, 1.535),
    (1.8388, 0.3, None),  # 15
    (0.0, 0.21, 1.517),
    (0.0, 0.5708, None),  # 17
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
