"""Zoom lens, 8 elements, 29.2 to 76.5 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15
    1: (41.232, 42.725091),
    2: (23.855, 51.78171),
    3: (3.9, 79.028558),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -9.988e-06, 6.1836e-09, -2.0792e-10, 7.322e-13, -1.3569e-15),
}  # fmt: skip


def rows(d7, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (46.392, 1.5, 1.77551),  # 1
        (22.92, 4.4, None),
        (46.082, 1.45, 1.713),
        (19.322, 3.8, None),
        (25.007, 5.6, 1.67339),  # 5
        (80.909, 0.05, 1.5179),
        (54.506, d7, None),
        (24.891, 4.05, 1.58913),
        (-85.435, 0.16, None),
        (19.125, 3.45, 1.5168),  # 10
        (122.331, 1.82, None),
        (-59.023, 4.55, 1.80741),
        (17.358, 2.45, None),
        (4379.433, 2.45, 1.59551),
        (-24.988, d15, None),  # 15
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
