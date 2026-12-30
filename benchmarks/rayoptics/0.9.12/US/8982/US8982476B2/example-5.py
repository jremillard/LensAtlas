"""Zoom lens, 12 elements, 11 to 22 mm, f/3.75 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.55  # no value depends on it

POSITIONS = {  # d6, d17, d19
    1: (18.95, 3.18, 4.32),
    2: (9.75, 2.23, 12.88),
    3: (3.0, 1.3, 25.02),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.80765, 4.7393e-05, 1.2777e-07, 9.2378e-10, 8.014e-12),
    14: (0.0, 0.00012892, 1.0224e-07, -9.3803e-09, -9.8935e-12),
}  # fmt: skip


def rows(d6, d17, d19):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (49.85, 1.6, 1.58313),  # 1
        (8.285, 10.06, None),
        (-60.286, 1.2, 1.72916),
        (19.148, 1.61, None),
        (23.684, 4.13, 1.91082),  # 5
        (-122.962, d6, None),
        (273.075, 1.79, 1.804),
        (-60.345, 3.5, None),
        (0.0, 2.0, None),
        (13.521, 3.59, 1.497),  # 10
        (-16.809, 0.8, 1.883),
        (16.281, 0.15, None),
        (13.245, 2.7, 1.58313),
        (-22.565, 0.15, None),
        (438.452, 0.8, 1.883),  # 15
        (8.948, 5.97, 1.66998),
        (-14.546, d17, None),
        (57.281, 0.8, 1.834),
        (17.781, d19, None),
        (149.796, 3.32, 1.48749),  # 20
        (-38.337, 0.8, 1.8),
        (-87.392, 16.0, None),  # 22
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
