"""Zoom lens, 17 elements, 17.55 to 82.49 mm, f/4 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.88  # no value depends on it

POSITIONS = {  # d5, d13, d14, d20, d25, d30
    1: (2.15, 14.25, 4.28, 0.8, 8.51, 37.990893),
    2: (14.6, 8.92, 1.72, 5.17, 4.14, 42.459712),
    3: (29.74, 2.92, 1.74, 8.72, 0.59, 40.349692),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    26: (-10.26, -2.115e-06, 2.291e-08, -2.042e-10, 7.843e-13, -1.184e-15),
}  # fmt: skip


def rows(d5, d13, d14, d20, d25, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (70.09, 1.4, 1.8467),  # 1
        (40.67, 7.75, 1.6031),
        (245.554, 0.12, None),
        (38.039, 5.6, 1.734),
        (95.781, d5, None),  # 5
        (37.381, 1.2, 1.7725),
        (8.805, 5.02, None),
        (-63.493, 1.0, 1.883),
        (34.473, 0.15, None),
        (16.938, 5.5, 1.8052),  # 10
        (-90.122, 0.72, None),
        (-28.71, 1.0, 1.804),
        (1023.879, d13, None),
        (0.0, d14, None),
        (-64.12, 0.8, 1.72),  # 15
        (16.736, 2.85, 1.4875),
        (-21.455, 0.15, None),
        (21.22, 4.3, 1.4875),
        (-11.251, 0.9, 1.6889),
        (-17.478, d20, None),  # 20
        (-253.454, 2.0, 1.8467),
        (-17.453, 0.8, 1.762),
        (39.012, 8.7, None),
        (-13.222, 1.2, 1.6031),
        (-20.538, d25, None),  # 25
        (111.866, 6.0, 1.5831),
        (-27.129, 2.01, None),
        (111.912, 6.0, 1.4875),
        (-22.245, 2.1, 1.8467),
        (-51.38, d30, None),  # 30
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
