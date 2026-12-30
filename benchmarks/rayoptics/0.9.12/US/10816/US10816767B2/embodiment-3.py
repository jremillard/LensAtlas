"""Miniature camera lens, 6 elements, 4.013 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.39535, -0.015129598, 0.009742329, -0.016981417, 0.012535573, -0.006678941, 0.003058094, -0.001835471),
    2: (0.85126, -0.010298437, -0.006103657, 0.004203447, -0.000586022, -0.008748837, 0.007172022, -0.00342535),
    3: (-17.922, 0.023628884, -0.035998319, -0.002095306, 0.038800388, -0.066469211, 0.03210178, -0.003650738),
    4: (8.2326, -0.044255473, -0.020108387, -0.034952525, 0.06056823, -0.06442011, 0.027662913, -0.002365208),
    5: (0.0, -0.080234987, -0.039730645, -0.050735526, -0.0052181, 0.02665619, 0.003211672, -0.002469588),
    6: (0.0, -0.051443644, 0.038521364, -0.14133215, 0.15245463, -0.087768648, 0.021607979, 6.51183e-05),
    7: (3.7214, -0.034152151, 0.049740678, 0.069923629, -0.057063498, -0.012641046, 0.021046804, -0.003839136),
    8: (-0.3012, 0.00639315, -0.03927271, 0.062706963, -0.0368749, 0.018031757, -0.002999955, -4.29264e-05),
    9: (-9.7194, 0.003150816, -0.1886045, 0.36084028, -0.43066134, 0.30161541, -0.11125484, 0.016581489),
    10: (-16.482, -0.15724541, 0.24165103, -0.2573706, 0.17113603, -0.063907446, 0.0124, -0.00097),
    11: (-8.0766, -0.15724541, 0.028945076, -0.002184933, -0.000216439, 9.69e-06, 6.9e-06, -6.35e-07),
    12: (-3.9015, -0.10454173, 0.016843353, -0.002921567, 0.000301513, -1.71e-05, 4.66e-07, -9.64e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.759, 0.338, 1.5629),  # 1
    (2.12, 0.248, None),
    (3.687, 0.428, 1.9069),
    (8.634, 0.309, None),
    (12.213, 0.279, 1.7198),  # 5
    (12.097, 0.222, None),
    (-2.976, 0.567, 1.53),
    (-1.513, 0.051, None),
    (-1.538, 0.25, 1.614),
    (-5.252, 0.201, None),  # 10
    (1.249, 0.894, 1.4982),
    (1.47899, 0.706, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.693, None),  # 14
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
