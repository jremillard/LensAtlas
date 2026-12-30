"""Compact zoom with a diffractive surface, 39.33 to 67.55 mm, example 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11
    1: (9.66639, 10.86),
    2: (5.71589, 22.64),
    3: (2.7, 38.09),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-18.859, -5.26777e-06, 2.22726e-07, 8.86103e-10, -3.3455e-11),
    2: (50.847, 5.74343e-05, 2.27456e-07, 1.25808e-08, -9.76059e-11),
    5: (7.81893e-05, 1.07097e-08, -3.17521e-10, 2.2942e-11, -5.12313e-13),
    7: (-106.045, -7.41004e-05, 3.70162e-06, -1.86312e-08, 1.36638e-10),
    8: (15.7542, 4.27535e-05, 5.62595e-08, 3.02944e-09, 1.27472e-10),
}  # fmt: skip


def rows(d6, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (56.50291, 2.0, 1.49241),  # 1
        (61.74751, 3.5449, None),
        (1526.90884, 10.05703, 1.51633),
        (-14.47316, 0.0, 1001.0),
        (-14.47267, 1.0, None),  # 5
        (0.0, d6, None),
        (-39.63888, 2.0, 1.49241),
        (-39.66031, 6.1061, None),
        (-8.66745, 0.0, 1001.0),
        (-8.66761, 1.5, 1.51633),  # 10
        (-24.55864, d11, None),  # 11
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
