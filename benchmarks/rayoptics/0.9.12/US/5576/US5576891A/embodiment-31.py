"""Zoom lens, 7 elements, 39.166 to 101.964 mm, f/4.6 to 8.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (15.68, 7.149902),
    2: (7.54, 30.45433),
    3: (2.5, 68.01949),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.2294, -5.48964e-06, -1.09334e-07, 3.40401e-09, -4.76263e-11),
    9: (-321.6379, 1.55055e-05, 2.07266e-07, -8.23575e-10, -2.01648e-11),
    10: (-0.29321, 4.36102e-06, 8.76323e-08, 5.04052e-10, -2.95139e-11),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (16.525, 2.09, 1.58144),  # 1
        (33.908, 1.83, None),
        (-15.646, 1.5, 1.883),
        (25.854, 3.19, 1.58913),
        (-19.888, 0.7, None),  # 5
        (57.01, 3.53, 1.58313),
        (-16.737, 0.5, None),
        (0.0, d8, None),
        (-195.265, 3.48, 1.70154),
        (-20.371, 1.58, None),  # 10
        (-16.226, 1.5, 1.7433),
        (639.303, 3.98, None),
        (-15.753, 1.8, 1.5168),
        (-44.861, d14, None),  # 14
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
