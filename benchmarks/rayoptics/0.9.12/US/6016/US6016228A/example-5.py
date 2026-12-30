"""Zoom lens, 7 elements, 8.9 to 26.699 mm, f/2.803 to 4.416. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.45  # no value depends on it

POSITIONS = {  # d2, d8, d9, d13, d15, d20
    1: (1.0, 18.799, 15.637, 5.363, 14.952, 1.999671),
    2: (12.535, 7.264, 12.496, 5.029, 18.427, 1.999864),
    3: (16.106, 3.693, 2.0, 7.764, 26.188, 1.998637),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -0.00013295, -4.9679e-07, -9.0848e-10, -4.599e-11),
    14: (0.0, -4.7875e-05, -1.9958e-08, 2.8214e-09, -1.2863e-11),
}  # fmt: skip


def rows(d2, d8, d9, d13, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (43.7492, 5.0, 1.6968),  # 1
        (161.9148, d2, None),
        (24.2833, 1.6, 1.6968),
        (12.8835, 5.2105, None),
        (-57.3267, 1.3, 1.6968),  # 5
        (14.5752, 4.5523, None),
        (17.8323, 2.0, 1.84666),
        (27.1091, d8, None),
        (0.0, d9, None),
        (10.7156, 5.0, 1.49241),  # 10
        (-28.6168, 0.15, None),
        (50.124, 1.0, 1.84666),
        (13.1907, d13, None),
        (29.056, 4.5, 1.49241),
        (-19.9778, d15, None),  # 15
        (0.0, 1.14, 1.54771),
        (0.0, 0.81, 1.54771),
        (0.0, 1.0, None),
        (0.0, 1.6, 1.514),
        (0.0, d20, None),  # 20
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
