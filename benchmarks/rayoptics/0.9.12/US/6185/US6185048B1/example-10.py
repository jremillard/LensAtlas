"""Zoom lens, 8 elements, 5.502 to 15.873 mm, f/2.78 to 4.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.28  # no value depends on it

POSITIONS = {  # d2, d7, d8, d13, d15
    1: (0.983, 8.3593, 6.5283, 2.2562, 4.979326),
    2: (5.3731, 3.9739, 4.2008, 3.7723, 5.788457),
    3: (8.0323, 1.3, 0.936, 5.1579, 7.699792),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-0.2184, -0.00031865, 2.3167e-07, 1.3223e-08, 1.92e-10),
    14: (0.0, -0.00011041, -2.7188e-06, 3.7776e-07, 0.0),
}  # fmt: skip


def rows(d2, d7, d8, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (16.5657, 3.6105, 1.48749),  # 1
        (570.4842, d2, None),
        (33.891, 0.8356, 1.84666),
        (5.4863, 2.6452, None),
        (-13.8594, 0.8, 1.48749),  # 5
        (7.7346, 2.602, 1.84666),
        (423.2622, d7, None),
        (0.0, d8, None),
        (8.6181, 3.347, 1.56384),
        (-16.8991, 0.1208, None),  # 10
        (7.7569, 2.8653, 1.7725),
        (258.5476, 0.7, 1.84666),
        (4.5291, d13, None),
        (9.7155, 2.4486, 1.56384),
        (-47.1886, d15, None),  # 15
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
