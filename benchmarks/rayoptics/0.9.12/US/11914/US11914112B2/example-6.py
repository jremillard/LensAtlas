"""Miniature camera lens, 6 elements, 4.75 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.9750302, -0.002384875, -0.0206595, 0.04381408, -0.08079461, 0.08544281, -0.05830022, 0.02471488, -0.005750494, 0.0005540787),
    3: (-19.55119, 0.05697526, -0.2015709, 0.2800827, -0.3309133, 0.3095938, -0.1954395, 0.07638912, -0.01663145, 0.001536609),
    4: (-9.736985, 0.04000033, -0.1304553, 0.238949, -0.4013344, 0.5002538, -0.379496, 0.1680704, -0.04036768, 0.004066065),
    5: (0.0, -0.1050058, 0.213248, -0.3595121, 0.5325768, -0.6176027, 0.4641987, -0.2048512, 0.04795002, -0.004576784),
    6: (0.0, -0.105737, 0.3016323, -0.4453393, 0.5455151, -0.5646294, 0.3963026, -0.1592878, 0.03141388, -0.002072926),
    7: (2.279627, -0.02733259, 0.112278, -0.02307943, -0.3266476, 0.8311421, -1.071945, 0.793167, -0.3156417, 0.05257192),
    8: (-4.690107, -0.09354906, 0.07987486, -0.1991423, 0.2919072, -0.2495017, 0.1101499, -0.01930015, 0.0, 0.0),
    9: (-0.2407197, -0.08544646, 0.07610593, -0.1771664, 0.2114299, -0.14217, 0.04956697, -0.006751261, 0.0, 0.0),
    10: (-0.4037057, -0.02394763, 0.1070787, -0.1629105, 0.1138702, -0.04569561, 0.009465648, -0.0007429063, 0.0, 0.0),
    11: (-5.467008, 0.05686192, -0.08094019, 0.04578826, -0.01657618, 0.004600627, -0.0009132977, 8.34582e-05, 0.0, 0.0),
    12: (0.0, 0.1430008, -0.2353096, 0.1358042, -0.04708597, 0.009999184, -0.001154015, 5.47225e-05, 0.0, 0.0),
    13: (0.0, 0.1115204, -0.1753555, 0.09700517, -0.03033602, 0.005516556, -0.0005349903, 2.128087e-05, 0.0, 0.0),
    14: (6.104675, -0.2268265, 0.1005901, -0.02222446, 0.002684135, -0.0001630619, 3.148502e-06, 6.130299e-08, 0.0, 0.0),
    15: (-8.869353, -0.1155683, 0.0573891, -0.01713826, 0.003099353, -0.0003349846, 1.972444e-05, -4.820834e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.3906, None),  # 1
    (2.049, 0.5105, 1.544),
    (2.6416, 0.1004, None),
    (2.3801, 0.7135, 1.544),
    (21.152, 0.03, None),  # 5
    (32.6634, 0.2308, 1.671),
    (4.6083, 0.3984, None),
    (5.8125, 0.3218, 1.671),
    (8.0153, 0.5455, None),
    (-9.4848, 0.4695, 1.535),  # 10
    (-2.5279, 0.0542, None),
    (0.0, 0.4, 1.661),
    (0.0, 0.2009, None),
    (8.627, 0.48, 1.535),
    (1.6107, 0.4, None),  # 15
    (0.0, 0.21, 1.517),
    (0.0, 0.5402, None),  # 17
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
