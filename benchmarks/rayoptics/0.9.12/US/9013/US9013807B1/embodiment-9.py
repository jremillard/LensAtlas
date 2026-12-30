"""Miniature camera lens, 6 elements, 4.06 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-20.0, -0.041162, -0.018413, 0.0017887, -0.0064028, 0.0034221, -0.0028363),
    3: (-8.7242, -0.055141, -0.015353, 0.00518, -0.0008558, -0.0019741, 0.00067832),
    4: (1.3579, -0.011588, -0.012903, 0.012563, -0.01163, 0.0058546, -0.0010714),
    5: (-7.9404, 0.017304, -0.010442, 0.0051732, -0.0046934, 0.0018873, -0.00026095),
    6: (-14.865, -0.025842, 0.0027247, 0.010219, -0.004632, 0.00058586, 0.0),
    7: (2.7051, -0.0096997, -0.013957, 0.0024823, -0.0011661, 0.00022387, 0.0),
    8: (-9.8715, 0.026086, -0.0023265, -0.0092844, 0.0040048, -0.0010049, 0.00012625),
    9: (-2.3627, 0.0078269, -0.0034892, 0.0012542, 0.00028958, -1.8065e-05, 0.0),
    10: (-12.114, 0.013984, -0.0010614, -0.00029724, 6.6994e-06, 5.2044e-06, 0.0),
    11: (-95.53, -0.0064613, 0.011091, -0.0045094, 0.00093504, -0.00010195, 4.61e-06),
    12: (-1.0, -0.067095, 0.0047501, 0.00045567, -8.2572e-05, -2.0728e-06, 7.501e-07),
    13: (-3.4491, -0.029856, 0.0040664, -0.0004028, 2.1325e-05, -8.9169e-07, 1.7036e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.033, None),  # 1
    (29.658, 0.676, 1.548),
    (-2.405, 0.156, None),
    (5.59, 0.455, 1.65),
    (2.096, 0.379, None),  # 5
    (5.262, 0.843, 1.53),
    (10.96, 0.334, None),
    (-5.738, 0.828, 1.535),
    (-1.211, 0.12, None),
    (-3.418, 0.28, 1.639),  # 10
    (-4.855, 0.1, None),
    (2.421, 0.59, 1.535),
    (1.017, 1.0, None),
    (0.0, 0.32, 1.517),
    (0.0, 0.248, None),  # 15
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
