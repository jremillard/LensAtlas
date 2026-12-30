"""Zoom lens, 7 elements, 5.893 to 17 mm, f/2.85 to 5.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (13.113, 5.018, 1.358, 0.9994043),
    2: (4.855, 11.307, 0.958, 0.9976623),
    3: (1.483, 17.0, 1.358, 0.9959867),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.6708342, 5.744836e-05, -1.527527e-06, 1.266336e-07, -3.326889e-09),
    6: (-1.8754729, -4.108016e-05, -8.628161e-06, 1.449087e-06, -1.167419e-07),
    12: (-4.8631148, -4.226433e-06, -3.977215e-06, -1.203615e-07, 8.33649e-09),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (162.368, 1.4, 1.80432),  # 1
        (5.683, 2.3, None),
        (10.056, 2.0, 1.84666),
        (25.123, d4, None),
        (0.0, 0.6, None),  # 5
        (8.809, 1.8, 1.5145),
        (-17.74, 0.25, None),
        (5.968, 2.5, 1.7859),
        (-11.149, 0.8, 1.72825),
        (3.348, d10, None),  # 10
        (17.042, 2.5, 1.58323),
        (-15.002, d12, None),
        (0.0, 1.7, 1.5168),
        (0.0, d14, None),  # 14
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
