"""Zoom lens, 5 elements, 39 to 78 mm, f/4.1 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (11.65, 11.14863),
    2: (7.35, 22.48219),
    3: (1.89, 51.2495),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.9568, -0.0001041, -2.961e-06, -4.347e-08, 4.559e-10),
    2: (0.0, -8.133e-05, -3.151e-06, -4.498e-08, 1.079e-09),
    8: (-1.0, 4.625e-05, 1.689e-07, 4.595e-09, -1.134e-11),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (14.599, 2.45, 1.58518),  # 1
        (12.503, 1.2, None),
        (158.198, 2.3, 1.6727),
        (20.606, 1.7, None),
        (24.337, 3.4, 1.5168),  # 5
        (-11.353, 2.2, None),
        (0.0, d7, None),
        (-24.65, 2.3, 1.58518),
        (-16.799, 4.1, None),
        (-10.402, 1.5, 1.77279),  # 10
        (-31.885, d11, None),  # 11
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
