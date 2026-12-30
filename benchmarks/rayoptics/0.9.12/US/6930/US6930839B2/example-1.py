"""Zoom lens, 6 elements, 6 to 17.3 mm, f/2.95 to 4.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d2, d9, d15
    1: (21.597, 1.0, 1.001323),
    2: (5.154, 10.165, 1.001213),
    3: (2.607, 14.254, 1.000524),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00037244, 1.5081e-05, -1.8789e-07, 6.5368e-10),
    2: (0.0, -0.00071541, 7.663e-06, 4.1941e-07, -1.0107e-08),
    5: (0.0, 0.00033144, 4.7309e-05, -1.0852e-05, 6.7862e-07),
    6: (0.0, 0.00071541, 6.4576e-05, -1.2229e-05, 7.4861e-07),
    13: (0.0, 0.0011793, 9.6628e-06, 3.2872e-07, 4.5109e-10),
}  # fmt: skip


def rows(d2, d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-24.0, 1.2, 1.5251),  # 1
        (8.537, d2, None),
        (8.946, 2.62, 1.7545),
        (-28.455, 1.88, None),
        (-14.577, 0.8, 1.84666),  # 5
        (155.719, 0.8, None),
        (0.0, 7.471, None),
        (21.53, 1.721, 1.7926),
        (-31.317, d9, None),
        (65.851, 0.8, 1.7985),  # 10
        (6.992, 0.1, None),
        (6.038, 2.772, 1.5251),
        (-37.83, 2.24, None),
        (0.0, 2.0, 1.5168),
        (0.0, d15, None),  # 15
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
