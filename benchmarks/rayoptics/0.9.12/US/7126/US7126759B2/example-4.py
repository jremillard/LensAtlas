"""Zoom lens, 16 elements, 17.55 to 53.4 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.88  # no value depends on it

POSITIONS = {  # d7, d15, d21, d28
    1: (40.9588, 1.35, 17.4155, 39.07577),
    2: (15.5365, 12.2553, 13.0928, 41.06452),
    3: (1.75, 23.9017, 6.0581, 51.25642),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-1.0, -4.0578e-06, -3.1727e-09, -1.9947e-11, 5.7711e-14, -9.4474e-17),
}  # fmt: skip


def rows(d7, d15, d21, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (40.9179, 2.0, 1.8061),  # 1
        (21.9529, 14.9387, None),
        (85.586, 2.0, 1.796681),
        (41.8649, 6.6331, None),
        (-88.8627, 1.3, 1.56907),  # 5
        (79.4414, 3.4131, 1.84666),
        (4482.0238, d7, None),
        (265.624, 4.1124, 1.6968),
        (-53.0226, 1.0, 1.80518),
        (-85.4782, 0.1, None),  # 10
        (48.4579, 1.0, 1.84666),
        (28.3332, 6.0, 1.48749),
        (609.7882, 4.738, None),
        (44.003, 5.8155, 1.6968),
        (-207.968, d15, None),  # 15
        (0.0, 1.2, None),
        (132.9964, 4.2981, 1.84666),
        (-24.6683, 1.0, 1.804),
        (52.5868, 2.6051, None),
        (-31.0252, 1.0, 1.804),  # 20
        (108.4429, d21, None),
        (1202.2229, 5.0, 1.49782),
        (-26.9875, 0.1, None),
        (152.4677, 2.7, 1.618),
        (-129.6517, 0.1, None),  # 25
        (54.2036, 6.0, 1.49782),
        (-30.0273, 1.0, 1.84666),
        (-162.9006, d28, None),  # 28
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
