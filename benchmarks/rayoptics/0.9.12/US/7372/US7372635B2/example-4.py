"""Zoom lens, 10 elements, 6.818 to 19.653 mm, f/3.57 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.34  # no value depends on it

POSITIONS = {  # d6, d11, d12, d19, d21
    1: (0.6, 5.66, 7.47, 2.5, 2.75),
    2: (3.47, 2.8, 4.74, 5.29, 2.69),
    3: (5.48, 0.8, 0.8, 9.19, 2.71),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -8.88876e-05, -2.05062e-08, -4.57479e-08, -3.03644e-10),
    6: (0.0, 2.05704e-06, 7.72185e-09, -1.95829e-08, -8.0847e-10),
    13: (0.0, -0.000257739, -3.58372e-06, 2.27081e-07, -1.65528e-08),
    14: (0.0, 0.000153919, 3.18624e-06, -2.93908e-07, -3.53209e-09),
    20: (0.0, 0.000582785, -2.69526e-05, 3.96147e-07, -5.0716e-08),
    21: (0.0, 0.000465781, -1.31534e-06, -1.58552e-06, 0.0),
}  # fmt: skip


def rows(d6, d11, d12, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (131.601, 0.8, 1.92286),  # 1
        (10.274, 1.71, None),
        (0.0, 7.4, 1.801),
        (0.0, 0.16, None),
        (16.442, 2.74, 1.7868),  # 5
        (-15.303, d6, None),
        (-32.168, 0.8, 1.883),
        (20.848, 0.7, None),
        (-22.286, 0.7, 1.883),
        (11.716, 1.72, 1.92286),  # 10
        (-119.952, d11, None),
        (0.0, d12, None),
        (8.583, 3.84, 1.59635),
        (-14.212, 0.15, None),
        (8.45, 3.92, 1.497),  # 15
        (-33.51, 0.7, 1.84666),
        (5.517, 0.3, None),
        (6.321, 0.7, 1.84666),
        (4.809, d19, None),
        (17.254, 2.41, 1.497),  # 20
        (-12.397, d21, None),
        (0.0, 0.88, 1.54771),
        (0.0, 0.89, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.6, None),  # 25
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
