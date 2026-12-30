"""Zoom eyepiece, 8 elements, 60.69 to 25.69 mm, f/3 to 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d15
    1: (22.87, 2.56, 35.612444),
    2: (10.09, 15.34, 32.965625),
}

ASPHERES = {  # surface: K, A4, A6
    5: (0.0, 4.377e-05, 2.15e-08),
    8: (0.0, 9.887e-06, 4.83e-09),
}  # fmt: skip


def rows(d2, d6, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (43.45, 3.5, 1.51633),  # 1
        (-65.106, d2, None),
        (-16.5, 1.5, 1.744),
        (84.318, 0.9, None),
        (-65.806, 1.5, 1.49176),  # 5
        (90.0, d6, None),
        (0.0, 4.0, 1.49176),
        (-48.357, 0.1, None),
        (216.203, 8.0, 1.51633),
        (-42.6, 0.1, None),  # 10
        (197.685, 3.5, 1.78472),
        (45.0, 12.9, 1.62041),
        (-45.0, 0.1, None),
        (45.0, 6.5, 1.51633),
        (360.0, d15, None),  # 15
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
print(json.dumps(out))
