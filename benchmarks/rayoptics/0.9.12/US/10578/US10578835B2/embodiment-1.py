"""Miniature camera lens, 6 elements, 4.122 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.47931, -0.013624871, 0.009163715, -0.014684706, 0.012702369, -0.008721947, 0.003614374, -0.000873236),
    2: (0.92131, -0.014108599, -0.004171618, 0.004660818, -0.001921062, -0.011941123, 0.007758041, -0.001496493),
    3: (-22.472, 0.02070282, -0.03629249, -0.001645111, 0.039107616, -0.066677019, 0.032512073, -0.003682533),
    4: (-2.8831, -0.045969295, -0.023102335, -0.035831812, 0.060378762, -0.064381502, 0.027746972, -0.002192747),
    5: (-9.2203e+18, -0.086569147, -0.044426019, -0.053211617, -0.004897178, 0.027083864, 0.003294818, -0.002710649),
    6: (-686370000000.0, -0.047154364, 0.044610284, -0.14172308, 0.15161548, -0.087969063, 0.02136664, 7.76678e-05),
    7: (3.5124, -0.036044622, 0.047771027, 0.06904833, -0.057064473, -0.012803119, 0.020719675, -0.003852066),
    8: (-0.30345, 0.003141756, -0.036625606, 0.063406055, -0.036375332, 0.0182365, -0.003021527, -0.000117534),
    9: (-8.1006, 0.002528892, -0.18562886, 0.36258052, -0.430617, 0.30134518, -0.11140829, 0.016572903),
    10: (-9.2573, -0.15995424, 0.24099831, -0.25745302, 0.17114676, -0.063898156, 0.0124, -0.000973),
    11: (-10.102, -0.15995424, 0.029457444, -0.002191334, -0.000214709, 1.02e-05, 6.83e-06, -6.53e-07),
    12: (-4.2896, -0.10563226, 0.016624113, -0.00293573, 0.000305894, -1.69e-05, 4.85e-07, -1.24e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.853, 0.417, 1.661),  # 1
    (2.395, 0.254, None),
    (3.914, 0.598, 1.7378),
    (9.734, 0.27, None),
    (-1440.387, 0.246, 1.7099),  # 5
    (-1440.489, 0.212, None),
    (-2.959, 0.542, 1.53),
    (-1.465, 0.047, None),
    (-1.476, 0.25, 1.614),
    (-4.942, 0.192, None),  # 10
    (1.503, 0.988, 1.5893),
    (1.655, 0.647, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.63, None),  # 14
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
