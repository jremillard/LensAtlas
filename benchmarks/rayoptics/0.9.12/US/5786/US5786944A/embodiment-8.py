"""Zoom lens, 6 elements, 82 to 158 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (5.025, 17.495, 29.015518),
    2: (13.271, 7.239, 55.004669),
    3: (18.355, 1.0, 80.021759),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -3.9419e-05, 8.1732e-08, -5.0904e-09, 6.3079e-11, -3.2886e-13),
    12: (0.0, -1.0528e-05, 9.688e-08, 2.0231e-09, -2.6508e-11, 2.6108e-13),
    15: (0.0, -3.3714e-05, 3.5844e-07, -8.0989e-09, 1.3636e-10, -7.8402e-13),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (24.753, 7.0, 1.691),  # 1
        (-170.668, 1.18, None),
        (-151.154, 1.98, 1.80741),
        (45.704, d4, None),
        (0.0, 0.86, None),  # 5
        (-36.3, 1.0, 1.78831),
        (1509.958, 0.82, None),
        (0.0, 3.23, None),
        (265.691, 3.35, 1.48749),
        (-16.318, 0.5, None),  # 10
        (0.0, d11, None),
        (-82.136, 1.79, 1.7985),
        (-24.995, 0.94, None),
        (-17.066, 0.8, 1.805),
        (-742.341, d15, None),  # 15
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
