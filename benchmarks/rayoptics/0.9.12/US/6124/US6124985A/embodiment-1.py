"""Zoom eyepiece, 7 elements, 60.57 to 25.69 mm, f/3 to 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d13
    1: (20.9, 2.37, 37.238175),
    2: (9.5, 13.76, 33.503312),
}

ASPHERES = {  # surface: K, A4, A6
    5: (0.0, 6.63e-05, 0.0),
    7: (0.0, -6.32e-06, 0.0),
    8: (0.0, 5.45e-06, 3.68e-09),
}  # fmt: skip


def rows(d2, d6, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (28.7, 4.0, 1.51633),  # 1
        (-176.08, d2, None),
        (-17.279, 1.5, 1.744),
        (43.0, 1.6, None),
        (-48.425, 1.5, 1.49176),  # 5
        (143.44, d6, None),
        (133.832, 10.0, 1.49176),
        (-26.0, 0.2, None),
        (197.685, 3.5, 1.78472),
        (45.0, 12.9, 1.62041),  # 10
        (-45.0, 0.2, None),
        (44.03, 9.5, 1.51633),
        (-712.969, d13, None),  # 13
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
