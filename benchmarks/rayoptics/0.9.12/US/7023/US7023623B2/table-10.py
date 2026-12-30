"""Zoom lens, 7 elements, 5.964 to 17.393 mm, f/2.8 to 5.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (15.529, 4.857, 3.341, 1.129545),
    2: (7.298, 11.061, 2.565, 1.109536),
    3: (1.65, 20.065, 2.314, 1.073024),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.742687, 1.45088e-05, 1.70813e-06, -6.25193e-08, 7.91262e-10),
    6: (-0.604891, -8.66906e-06, 1.37873e-06, -8.55598e-08, 8.5368e-10),
    13: (0.682611, -0.000127919, 8.92286e-06, -4.14031e-07, 7.67921e-09),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (61.136, 1.5, 1.75016),  # 1
        (5.435, 2.63, None),
        (10.744, 1.73, 1.84666),
        (24.549, d4, None),
        (0.0, 0.9, None),  # 5
        (7.89, 1.68, 1.80431),
        (42.884, 1.076, None),
        (9.227, 1.4, 1.7725),
        (-78.853, 0.6, 1.84666),
        (5.313, 0.635, None),  # 10
        (76.126, 1.2, 1.834),
        (-23.315, d12, None),
        (15.967, 1.8, 1.66556),
        (-104.75, d14, None),
        (0.0, 2.1, 1.5168),  # 15
        (0.0, d16, None),  # 16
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
