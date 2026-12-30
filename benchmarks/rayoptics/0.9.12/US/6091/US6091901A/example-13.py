"""Zoom lens, 8 elements, 31.23 to 153 mm, f/4.6 to 13.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14, d16
    1: (1.75, 3.0, 16.37, 5.956829),
    2: (33.52, 16.63, 2.0, 66.242762),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (10.432, -0.00012751, -1.969e-06, 6.2238e-08, -1.8774e-09),
    14: (0.0, 4.3482e-05, 9.5367e-08, -2.0319e-09, 9.6226e-11),
    16: (0.0, -5.6714e-05, 1.5549e-07, -5.7381e-10, 6.3284e-13),
}  # fmt: skip


def rows(d4, d10, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (429.85, 1.2, 1.65856),  # 1
        (21.446, 0.59, None),
        (22.077, 4.39, 1.62056),
        (-166.599, d4, None),
        (-80.714, 1.0, 1.87648),  # 5
        (27.313, 2.33, 1.847),
        (502.78, 0.2, None),
        (20.107, 2.09, 1.70913),
        (288.922, 0.55, None),
        (0.0, d10, None),  # 10
        (-39.838, 1.0, 1.85695),
        (57.388, 2.36, None),
        (68.729, 5.0, 1.487),
        (-9.69, d14, None),
        (-13.837, 1.75, 1.697),  # 15
        (141.88, d16, None),  # 16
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
print(json.dumps(out))
