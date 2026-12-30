"""Zoom lens, 7 elements, 5.14 to 41.10 mm, f/2.31 to 8.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d12, d14, d18
    1: (18.751, 5.826, 1.605, 0.6),
    2: (1.913, 27.121, 5.709, 0.6),
    3: (0.645, 50.749, 3.244, 0.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, -0.000233642, -3.728988e-07, 8.637718e-08, 0.0),
    4: (-1.0, -0.0003869736, 0.0, 0.0, 0.0),
    6: (-0.033128, -0.000126702, 3.553929e-06, 7.936722e-08, 4.259193e-09),
    7: (2065.036257, 0.000170936, 4.598652e-06, 3.698151e-07, 0.0),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-42.759, 1.374, 1.842),  # 1
        (7.253, 2.256, None),
        (18.664, 1.506, 2.099),
        (49.953, d4, None),
        (0.0, 0.0, None),  # 5
        (7.598, 2.943, 1.849),
        (222.874, 0.189, None),
        (8.593, 1.653, 1.827),
        (-9.008, 0.443, 1.852),
        (4.606, 0.794, None),  # 10
        (-85.465, 0.929, 1.743),
        (-19.667, d12, None),
        (29.888, 2.929, 1.437),
        (-15.103, d14, None),
        (0.0, 0.3, 1.517),  # 15
        (0.0, 0.3, None),
        (0.0, 0.5, 1.517),
        (0.0, d18, None),  # 18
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
