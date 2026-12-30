"""Zoom lens, 6 elements, 6.3 to 17.96 mm, f/2.77 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d11, d13, d17
    1: (16.151, 1.162, 8.836, 0.5897502),
    2: (8.449, 11.714, 4.414, 0.5899205),
    3: (1.974, 20.715, 3.473, 0.5914635),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00056843192, -1.3048405e-05, 1.628769e-07, -5.458514e-10),
    2: (0.0, 6.268453e-05, -1.0369037e-05, -6.5389889e-07, 0.0),
    6: (0.0, -0.00044881137, -3.8180637e-06, -3.9267352e-07, 1.5576222e-08),
    10: (0.0, -1.4868e-05, 2.5755382e-05, 3.0151679e-06, 0.0),
    11: (0.0, -6.6014131e-05, 8.8971029e-06, 3.0528981e-06, 0.0),
    12: (0.0, -0.00063415399, -1.0673603e-05, 8.7414357e-07, 0.0),
    13: (0.0, -0.0003803783, -9.2205726e-06, 7.0526678e-07, -2.3456065e-09),
}  # fmt: skip


def rows(d4, d11, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-25.0, 1.8, 1.53048),  # 1
        (5.631, 3.2, None),
        (10.476, 2.4, 1.62017),
        (25.427, d4, None),
        (0.0, 0.4, None),  # 5
        (7.9, 3.5, 1.53048),
        (-15.453, 0.981, None),
        (-150.324, 1.275, 1.62017),
        (7.278, 1.055, None),
        (36.37, 1.453, 1.53048),  # 10
        (-12.27, d11, None),
        (-19.803, 2.6, 1.53048),
        (-10.5, d13, None),
        (0.0, 0.5, 1.54426),
        (0.0, 1.0, None),  # 15
        (0.0, 0.5, 1.5168),
        (0.0, d17, None),  # 17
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
