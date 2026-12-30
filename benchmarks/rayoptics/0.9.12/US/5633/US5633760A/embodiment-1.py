"""Zoom lens, 7 elements, 28.381 to 54.88 mm, f/4.1 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (12.3785, 7.004303),
    2: (6.7141, 20.55638),
    3: (3.0667, 37.430303),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.23, 4.272e-05, -1.438e-07, 3.567e-09, -3.526e-11),
    11: (0.63, 3.601e-05, 2.905e-07, -2.725e-09, 4.734e-11),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-56.7375, 1.507, 1.7433),  # 1
        (46.9891, 4.2069, None),
        (21.5348, 3.3907, 1.62588),
        (-27.3792, 0.6907, None),
        (-14.752, 2.0721, 1.72342),  # 5
        (11.5089, 3.3907, 1.56883),
        (-21.2932, 0.1256, None),
        (35.8644, 2.7628, 1.48749),
        (-16.1165, 1.507, None),
        (0.0, d10, None),  # 10
        (-31.3517, 3.3907, 1.7433),
        (-20.9159, 4.6465, None),
        (-10.319, 1.2558, 1.6516),
        (-76.0103, d14, None),  # 14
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
