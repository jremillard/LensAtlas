"""Wide-angle lens, 7 elements, 4.28 mm, f/1.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-99.0, 0.011767, 0.0018967, -0.0011916, 0.00037415, -6.3162e-05, 0.0, 0.0, 0.0, 0.0),
    2: (-94.1064, 0.028078, -0.0049, 0.0031846, -0.00091557, 8.1337e-05, 0.0, 0.0, 0.0, 0.0),
    3: (-0.5199, 0.0042608, -0.013238, 0.019875, -0.027443, 0.023575, -0.01158, 0.0024672, 0.0, 0.0),
    4: (-52.8602, 0.029007, -0.069232, 0.076777, -0.070526, 0.043145, -0.014971, 0.0027781, 0.0, 0.0),
    6: (-82.8902, -0.024769, -0.023248, 0.036446, -0.070457, 0.083199, -0.060346, 0.024899, -0.0043722, 0.0),
    7: (11.6555, -0.031222, 0.0022347, -0.036789, 0.071607, -0.08251, 0.057219, -0.021722, 0.0034401, 0.0),
    8: (2.6158, -0.080242, 0.11048, -0.35447, 0.67408, -0.81722, 0.63944, -0.30983, 0.083931, -0.009635),
    9: (7.0606, -0.091257, 0.15983, -0.25209, 0.25312, -0.16583, 0.070948, -0.019092, 0.0029203, -0.00019089),
    10: (19.5116, -0.11551, 0.2449, -0.26571, 0.18132, -0.081803, 0.024351, -0.0046033, 0.00049939, -2.3544e-05),
    11: (-2.0973, -0.034474, 0.07316, -0.073349, 0.04137, -0.014117, 0.0029979, -0.00038781, 2.7936e-05, -8.5872e-07),
    12: (-73.6082, 0.10948, -0.078288, 0.027982, -0.0072839, 0.001549, -0.00027176, 3.4044e-05, -2.4826e-06, 7.663e-08),
    13: (-0.0912, 0.081866, -0.065942, 0.023441, -0.005426, 0.00085716, -9.1432e-05, 6.2758e-06, -2.487e-07, 4.2975e-09),
    14: (-6.4847, -0.042696, -0.019011, 0.010363, -0.0021091, 0.00024012, -1.6579e-05, 6.9055e-07, -1.5998e-08, 1.5859e-10),
    15: (-3.4468, -0.048571, 0.0057973, 0.00024215, -0.00014006, 1.663e-05, -1.0114e-06, 3.384e-08, -5.7078e-10, 3.4922e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-102.8605, 0.3937, 1.65),  # 1
    (-28.7179, 0.04, None),
    (2.7137, 0.4979, 1.55),
    (4.6971, 0.1214, None),
    (0.0, 0.2201, None),  # 5
    (24.9836, 0.592, 1.55),
    (-5.0763, 0.4112, None),
    (-3.215, 0.4633, 1.68),
    (-8.4742, 0.3148, None),
    (-9.8847, 0.8395, 1.55),  # 10
    (-1.9519, 0.04, None),
    (11.9048, 0.5889, 1.67),
    (5.9631, 0.3597, None),
    (1.4051, 0.4943, 1.53),
    (0.9502, 0.8258, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.3984, None),  # 17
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
