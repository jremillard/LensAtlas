"""Zoom condenser of an endoscope light source, 6 elements, 20 to 30 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8
    1: (2.5368, 6.7563),
    2: (8.756, 0.537),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12
    1: (-1.0, 0.030397, -4.4557e-07, -8.1291e-09, -1.1544e-10, 7.086e-14, 8.9393e-17),
    11: (0.0, 0.0, -0.00011635, 1.3621e-08, -2.3693e-12, -7.5056e-16, 0.0),
}  # fmt: skip


def rows(d6, d8):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (0.0, 21.0, 1.52307),  # 1
        (-35.806, 23.2462, None),
        (-87.752, 8.5, 1.78472),
        (-12.9631, 0.5, None),
        (25.5117, 5.0, 1.78472),  # 5
        (-72.7837, d6, None),
        (-17.8771, 2.0, 1.78472),
        (37.4876, d8, None),
        (23.9643, 7.0, 1.78472),
        (-45.5117, 0.1, None),  # 10
        (14.3629, 6.0, 1.78472),
        (-231.506, 9.44, None),  # 12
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
                coefs=[*terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
print(json.dumps(out))
