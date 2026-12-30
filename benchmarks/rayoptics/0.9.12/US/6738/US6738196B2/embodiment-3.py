"""Projection lens, 14 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d15, d17, d27
    1: (0.4739, 0.328, 0.397, 0.3096, 0.486307),
    2: (0.382, 0.2452, 0.5903, 0.2909, 0.486361),
    3: (0.3013, 0.2167, 0.8008, 0.1897, 0.486331),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (-0.0148, -0.07661, 0.009505, -0.04604, 0.009532),
}  # fmt: skip


def rows(d6, d12, d15, d17, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (1.6072, 0.0844, 1.801),  # 1
        (1.0271, 0.1524, None),
        (2.6389, 0.0708, 1.834),
        (1.2132, 0.2434, None),
        (-2.5631, 0.0626, 1.72916),  # 5
        (3.4426, d6, None),
        (10.0372, 0.2165, 1.7725),
        (-2.4547, 0.0068, None),
        (2.9188, 0.0653, 1.57501),
        (1.6581, 0.2292, 1.816),  # 10
        (-10.1866, 0.5172, None),
        (0.0, d12, None),
        (6.3095, 0.2627, 1.64),
        (-0.7905, 0.0436, 1.72),
        (-1.9157, d15, None),  # 15
        (-1.4753, 0.0408, 1.60342),
        (5.8621, d17, None),
        (-1.0593, 0.0517, 1.84667),
        (1.5571, 0.2744, 1.56384),
        (-1.46, 0.0068, None),  # 20
        (3.5899, 0.3113, 1.834),
        (-1.6946, 0.0174, None),
        (2.4423, 0.0082, 1.52771),
        (3.1161, 0.2062, 1.63854),
        (-8.0842, 0.0272, None),  # 25
        (0.0, 0.8716, 1.51633),
        (0.0, d27, None),  # 27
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
print(json.dumps(out))
