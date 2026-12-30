"""Zoom lens, 11 elements, 5.9 to 35.404 mm, f/3.6 to 3.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d10, d19, d21
    1: (1.0, 16.155, 1.928, 1.000166),
    2: (8.393, 6.412, 6.451, 1.00049),
    3: (18.941, 1.011, 8.975, 0.99975),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-15.51346, 0.000119918, -1.08642e-06, 1.01994e-08, -4.97906e-11),
    12: (0.54508, -0.00029381, -5.7652e-06, 8.86556e-08, -1.12299e-08),
    17: (-2185.272, 0.000631874, 1.34142e-05, 4.20069e-07, 3.70498e-09),
}  # fmt: skip


def rows(d5, d10, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (38.793, 1.0, 1.84666),  # 1
        (22.685, 4.517, 1.497),
        (124.293, 0.1, None),
        (22.311, 2.647, 1.883),
        (49.396, d5, None),  # 5
        (35.371, 0.8, 1.7552),
        (5.412, 4.129, None),
        (-13.289, 0.8, 1.58913),
        (7.995, 2.469, 1.84666),
        (421.332, d10, None),  # 10
        (0.0, 0.1, None),
        (7.562, 1.898, 1.734),
        (-38.284, 2.067, None),
        (-35.087, 0.8, 1.834),
        (7.872, 2.492, 1.744),  # 15
        (-4.88, 1.587, 1.80518),
        (551.001, 5.986, None),
        (9.387, 1.699, 1.51742),
        (21.436, d19, None),
        (0.0, 1.98, 1.5168),  # 20
        (0.0, d21, None),  # 21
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
