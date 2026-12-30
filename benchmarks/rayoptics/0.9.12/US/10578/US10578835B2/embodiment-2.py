"""Miniature camera lens, 6 elements, 3.924 mm, f/2.0001. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.426, -0.01537242, 0.006834532, -0.015700866, 0.012376787, -0.008108838, 0.003729723, -0.001370913),
    2: (0.69536, -0.022784753, -0.003398145, 0.004056935, -0.003854763, -0.013573571, 0.006555927, -0.00107075),
    3: (-12.93, 0.031953922, -0.032638553, -0.002281868, 0.042942233, -0.075492587, 0.037883917, -0.006480622),
    4: (13.414, -0.04338937, -0.023665918, -0.035804021, 0.061065519, -0.064394711, 0.027462632, -0.002242592),
    5: (-1.5057e+39, -0.086547157, -0.043946953, -0.048371536, -0.00434654, 0.025533801, 0.003494846, -0.002336029),
    6: (-593470.0, -0.052039734, 0.04242308, -0.14154422, 0.15224063, -0.087976203, 0.021008873, 6.29415e-05),
    7: (3.4741, -0.037105426, 0.053460012, 0.06319378, -0.053478035, -0.011889845, 0.019465791, -0.003655598),
    8: (-0.29799, 0.000288069, -0.03776778, 0.062225079, -0.036309525, 0.018586007, -0.002865301, -2.90003e-05),
    9: (-8.5722, 0.002388552, -0.19192685, 0.36363221, -0.42899068, 0.30056232, -0.11114021, 0.016559269),
    10: (-16.632, -0.1543714, 0.2388194, -0.25740519, 0.17162132, -0.063989801, 0.0124, -0.000971),
    11: (-7.052, -0.1543714, 0.028578262, -0.002204944, -0.00020057, 1.32e-05, 5.56e-06, -5.34e-07),
    12: (-3.8018, -0.10424866, 0.016185852, -0.002782136, 0.000291935, -1.78e-05, 5.8e-07, -1.18e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.91, 0.227, 1.5122),  # 1
    (2.073, 0.168, None),
    (3.229, 0.664, 1.7616),
    (12.751, 0.289, None),
    (3212.137, 0.235, 1.7286),  # 5
    (3212.424, 0.237, None),
    (-3.0, 0.574, 1.53),
    (-1.472, 0.055, None),
    (-1.506, 0.314, 1.614),
    (-4.783, 0.181, None),  # 10
    (1.246, 0.917, 1.5216),
    (1.377078, 0.717, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.7, None),  # 14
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
