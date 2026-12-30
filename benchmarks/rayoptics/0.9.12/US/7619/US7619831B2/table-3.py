"""Zoom projection lens, 11 elements, 15.91 to 30.76 mm, f/2.29 to 3.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d7, d19, d21
    1: (23.99, 34.0, 0.4909123),
    2: (8.14, 46.86, 0.4782786),
    3: (1.05, 58.04, 0.4601498),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-3.9661, 5.6879e-05, -6.0389e-08, 1.0512e-09, -6.1141e-12, 2.388e-14),
    7: (0.0, -1.0751e-05, -3.3272e-08, 5.4936e-11, -6.034e-13, 0.0),
    14: (108.88, 2.6858e-05, 1.3148e-08, 2.3994e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (24.935, 2.07, 1.80139),  # 1
        (12.121, 6.98, None),
        (-32.588, 6.0, 1.8061),
        (16.418, 11.18, 1.72825),
        (-24.371, 1.46, None),  # 5
        (-14.286, 3.5, 1.80139),
        (-23.535, d7, None),
        (29.768, 6.09, 1.48749),
        (-165.075, 0.2, None),
        (33.699, 4.08, 1.497),  # 10
        (-655.349, 4.22, None),
        (-43.486, 2.73, 1.7725),
        (19.416, 5.36, 1.5067),
        (-160.686, 0.2, None),
        (34.3, 8.05, 1.48749),  # 15
        (-27.333, 0.86, None),
        (297.392, 1.2, 1.8042),
        (19.83, 7.57, 1.48749),
        (-50.107, d19, None),
        (0.0, 3.0, 1.48745),  # 20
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
