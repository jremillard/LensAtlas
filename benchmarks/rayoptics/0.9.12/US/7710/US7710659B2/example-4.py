"""Zoom projection lens, 9 elements, focal length 1 to 1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d3, d5, d8, d15, d19
    1: (0.878, 0.531, 0.294, 0.051, 0.2517801),
    2: (0.73, 0.391, 0.437, 0.196, 0.2461508),
    3: (0.665, 0.313, 0.514, 0.262, 0.2438951),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (0.0, -0.04538, 0.7446, -6.281, 21.05, -40.43, 41.81, -19.52, 0.9295),
    9: (0.0, 0.0, 1.214, 0.0, -8.858, 0.0, 30.61, 0.0, -58.22),
    10: (0.0, 0.0, 1.561, 0.0, -8.429, 0.0, 29.14, 0.0, -57.39),
}  # fmt: skip


def rows(d3, d5, d8, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (31.813, 0.072, 1.58913),  # 1
        (0.907, 0.008, 1.52771),
        (0.793, d3, None),
        (1.575, 0.196, 1.834),
        (-47.878, d5, None),  # 5
        (1.962, 0.264, 1.834),
        (-1.56, 0.064, 1.80517),
        (6.194, d8, None),
        (-3.523, 0.08, 1.80348),
        (3.887, 0.175, None),  # 10
        (-0.835, 0.058, 1.75519),
        (1.889, 0.344, 1.618),
        (-1.103, 0.011, None),
        (10.07, 0.351, 1.497),
        (-1.206, d15, None),  # 15
        (4.034, 0.222, 1.834),
        (-4.034, 0.2, None),
        (0.0, 1.244, 1.51633),
        (0.0, d19, None),  # 19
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
