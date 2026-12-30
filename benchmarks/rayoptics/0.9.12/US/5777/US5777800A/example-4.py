"""Zoom lens, 5 elements, 39.2 to 117 mm, f/3.7 to 11.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (17.47, 8.045192),
    2: (9.14, 34.009735),
    3: (4.3, 78.970683),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.91062, -5.7532e-05, -8.7331e-07, -6.7835e-09, 0.0, 0.0),
    4: (0.30423, 1.2343e-05, -5.7869e-07, -2.8616e-09, 0.0, 0.0),
    7: (-0.93419, 5.2532e-05, 2.1826e-07, -4.2841e-10, -3.7412e-11, 3.0056e-13),
    8: (0.00041989, -1.9871e-06, 3.3377e-08, -1.9432e-09, -1.2764e-11, -6.3404e-14),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.2, 1.84666),  # 1
        (78.467, 1.2, None),
        (21.135, 2.0, 1.583),
        (20.398, 5.17, None),
        (77.874, 6.0, 1.51633),  # 5
        (-14.299, d6, None),
        (-35.222, 3.4, 1.497),
        (-23.353, 4.97, None),
        (-11.039, 1.5, 1.713),
        (-39.63, d10, None),  # 10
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
