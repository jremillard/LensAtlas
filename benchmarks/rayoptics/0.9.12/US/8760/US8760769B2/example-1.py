"""Zoom lens, 5 elements, 4.326 to 16.77 mm, f/2.605 to 5.433. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d8, d13
    1: (1.0, 13.9, 2.92),
    2: (5.143, 5.212, 7.465),
    3: (1.0, 1.934, 14.886),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.3232422, 0.0002378219, -9.47964e-07, 1.503126e-08, -1.653783e-10, 0.0, 0.0, 0.0),
    2: (-0.05487345, 5.057938e-05, 1.609065e-06, -1.757842e-08, -1.203175e-10, -2.064675e-12, -1.617405e-14, 0.0),
    5: (-1.85, -0.001260197, -5.691917e-05, -4.67993e-06, 1.61075e-07, 2.28449e-08, -2.748551e-10, 0.0),
    6: (0.5, -0.001864404, -0.0001171388, 9.509283e-07, 4.363748e-07, 0.0, 0.0, 0.0),
    10: (-0.7513911, 0.001037444, -1.231682e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-0.2611095, 0.0, -4.218384e-06, -6.239724e-07, -4.182303e-08, 0.0, 0.0, 0.0),
    12: (-1.4, 5.532891e-05, -1.923531e-05, -4.376703e-06, -1.011446e-06, 0.0, 0.0, 0.0),
    13: (0.9478743, 0.001695413, 0.0002328653, -9.189209e-06, -2.252695e-06, -5.441142e-08, -2.072506e-08, 4.98829e-09),
}  # fmt: skip


def rows(d4, d8, d13):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (22.894, 0.9, 1.5247),  # 1
        (9.756, 5.0, None),
        (0.0, 11.0, 1.713),
        (0.0, d4, None),
        (11.39, 1.26, 1.6142),  # 5
        (150.296, 0.585, None),
        (-7.726, 0.612, 1.618),
        (16.195, d8, None),
        (0.0, 0.14, None),
        (3.534, 2.21, 1.497),  # 10
        (-13.825, 0.07, None),
        (7.89, 0.72, 1.6142),
        (3.867, d13, None),
        (0.0, 0.3, 1.51633),
        (0.0, 6.5844, None),  # 15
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
