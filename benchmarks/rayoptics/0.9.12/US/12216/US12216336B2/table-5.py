"""Wide-angle lens, 9 elements, 3.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.037938, -0.010448, 0.0029031, -0.00055858, 6.9739e-05, -4.9228e-06, 1.466e-07),
    2: (0.0, 0.0091676, -0.0048413, 0.0019836, -0.00057425, 8.9582e-05, -6.9717e-06, 2.1531e-07),
    3: (0.0, -0.049747, 0.0050044, 0.0069809, -0.0035674, -0.00065302, 0.00050369, -6.6587e-05),
    4: (0.0, 0.0048094, 0.053456, -0.09455, 0.20269, -0.2068, 0.10995, -0.022575),
    5: (0.0, 0.0048417, 0.020671, -0.048556, 0.086289, -0.08907, 0.049771, -0.012346),
    6: (0.0, 0.0049199, -0.010749, 0.046069, -0.084285, 0.084697, -0.042348, 0.007887),
    8: (0.0, -0.0029413, -0.0032993, -0.0054086, 0.009866, -0.010099, 0.0049135, -0.00087763),
    9: (0.0, -0.053822, -0.0096333, 0.016003, -0.018974, 0.012261, -0.0044543, 0.00069183),
    10: (0.0, -0.046605, -0.027523, 0.017933, -0.0048022, -0.00013847, 0.00057475, -0.00010942),
    11: (0.0, -0.043181, -0.013115, 0.013745, -0.0047468, 0.00064704, 4.7316e-05, -1.5114e-05),
    12: (0.0, -0.08292, 0.050798, -0.018875, 0.0042126, -0.00050916, 2.1853e-05, 6.3997e-07),
    13: (0.0, -0.15889, 0.064772, -0.015432, 0.00099554, 0.00052222, -0.00013419, 9.6579e-06),
    14: (-1.2021, -0.072405, 0.0091457, 0.00062526, -0.00065111, 0.00014075, -1.347e-05, 4.9442e-07),
    15: (0.0, 0.02902, -0.025113, 0.0084619, -0.0010887, -8.2192e-06, 1.3225e-05, -8.0135e-07),
    16: (-0.8344, -0.13062, 0.0061212, 0.0076984, -0.0024028, 0.0003318, -2.3359e-05, 6.8326e-07),
    17: (-1.0163, -0.15947, 0.044679, -0.0070921, 0.00064635, -3.143e-05, 6.2176e-07, 8.0601e-10),
    18: (-0.9473, -0.05373, 0.029304, -0.0061871, 0.00066577, -3.6856e-05, 9.0777e-07, -5.2062e-09),
    19: (0.0, -0.031153, 0.0073112, -0.0010378, 8.6988e-05, -4.3627e-06, 1.223e-07, -1.4856e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-323.5884, 0.6569, 1.57),  # 1
    (4.571, 0.3096, None),
    (1.9513, 0.3023, 1.67),
    (1.8609, 0.7041, None),
    (8.6631, 0.3266, 1.54),  # 5
    (-294.5213, 0.0455, None),
    (0.0, 0.2276, None),
    (18.4932, 0.7604, 1.54),
    (-3.7384, 0.3842, None),
    (8.9082, 0.3285, 1.67),  # 10
    (6.0581, 0.1161, None),
    (5.601, 0.5501, 1.54),
    (3.8703, 0.2282, None),
    (2.3359, 1.0142, 1.54),
    (-4.2418, 0.4721, None),  # 15
    (2.8027, 0.25, 1.67),
    (2.5147, 0.4341, None),
    (-3.5412, 0.25, 1.67),
    (6.6052, 0.1892, None),
    (0.0, 0.21, 1.52),  # 20
    (0.0, 0.54, None),  # 21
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
