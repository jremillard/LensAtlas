"""Wide-angle lens, 6 elements, 1.76 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.088  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.2781521, -0.3015842, 0.2606386, -0.1676771, 0.07674088, -0.02406682, 0.004875989, -0.0005718133, 2.944513e-05),
    2: (-0.7390376, 0.3792599, 0.05584033, -1.481255, 4.66831, -8.594202, 10.2434, -7.766208, 3.298971, -0.5827516),
    3: (-3.092088, 0.00222651, -0.1853467, 0.7341939, -2.420014, 5.046336, -6.757715, 5.510425, -2.424335, 0.4356516),
    4: (13.13663, -0.1561706, -0.6049004, 4.626392, 37.19089, -635.6724, 3634.586, -10468.45, 15255.29, -8914.448),
    6: (0.0, -0.291223, 0.8680519, -7.710468, 44.02036, -180.8734, 557.4289, -1278.191, 1766.945, -990.7944),
    7: (5.752618, -0.3110338, -0.259997, 5.552412, -41.90011, 179.5815, -469.4341, 739.3202, -645.9792, 238.9583),
    8: (0.0, -0.592111, 0.6338669, -3.820469, 23.38458, -83.56892, 185.5945, -249.9509, 184.6426, -57.07372),
    9: (0.0, -0.2486113, 0.02010226, 0.6166277, -0.7605009, -0.5663548, 3.065396, -4.073813, 2.418947, -0.5429153),
    10: (0.0, 0.07830053, -0.09392281, -0.2912468, 1.354676, -2.639345, 2.84027, -1.740307, 0.5702222, -0.07762985),
    11: (-4.574402, -0.1302702, 0.226029, -0.2507796, 0.1672448, -0.01227799, -0.08542629, 0.06428021, -0.01850307, 0.001907643),
    12: (-1.508438, -0.1586131, 0.1130553, -0.1406226, 0.1261178, -0.06927482, 0.0223435, 0.004132813, 0.0004067346, -1.654861e-05),
    13: (-5.340238, -0.01484562, -0.0388092, 0.03405309, -0.01533266, 0.004089712, -0.0006723899, 6.692402e-05, -3.755819e-06, 9.411929e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-11.3015, 0.3744, 1.535),  # 1
    (1.6192, 0.6382, None),
    (2.5697, 0.8538, 1.614),
    (4.2172, 0.0499, None),
    (0.0, -0.0054, None),  # 5
    (2.3116, 0.5946, 1.544),
    (-2.0759, 0.1757, None),
    (-11.1491, 0.3036, 1.671),
    (5.6536, 0.1501, None),
    (-23.9964, 0.9417, 1.535),  # 10
    (-0.8316, 0.0251, None),
    (1.8782, 0.4519, 1.639),
    (0.7519, 0.5, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.637, None),  # 15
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
