"""Zoom lens, 11 elements, 5.07 to 17.4 mm, f/3.6 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17
    1: (0.6, 10.22, 6.32, 1.51),
    2: (6.46, 4.36, 4.36, 3.48),
    3: (10.32, 0.5, 2.05, 5.78),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -8.96007e-05, 9.20191e-08, -9.46895e-09, -3.43126e-10),
    6: (0.0, -4.66055e-05, 3.45368e-07, -2.10437e-08, -4.7011e-11),
    12: (0.0, -0.000250803, -3.40928e-05, 6.25715e-06, -4.27674e-07),
    13: (0.0, -0.000100039, -2.55299e-05, 5.64606e-06, -4.33993e-07),
    15: (0.0, -0.000348071, -4.8751e-06, 1.54082e-06, -9.8901e-08),
}  # fmt: skip


def rows(d6, d11, d14, d17):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (61.265, 0.8, 2.00069),  # 1
        (10.388, 1.94, None),
        (0.0, 8.4, 1.90366),
        (0.0, 0.3, None),
        (16.191, 2.55, 1.8208),  # 5
        (-23.992, d6, None),
        (75.7, 0.5, 1.883),
        (7.487, 1.13, None),
        (-18.197, 0.45, 1.883),
        (6.886, 1.22, 1.92286),  # 10
        (76.975, d11, None),
        (9.531, 1.53, 1.6779),
        (-55.362, 1.0, None),
        (0.0, d14, None),
        (8.917, 2.75, 1.62299),  # 15
        (-6.211, 0.54, 1.92286),
        (-11.293, d17, None),
        (-22.013, 0.5, 2.0033),
        (4.213, 2.98, 1.64),
        (11.057, 0.9, None),  # 20
        (12.761, 1.88, 1.84666),
        (-47.501, 3.51, None),
        (0.0, 0.5, 1.5168),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.5168),  # 25
        (0.0, 0.37, None),  # 26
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
