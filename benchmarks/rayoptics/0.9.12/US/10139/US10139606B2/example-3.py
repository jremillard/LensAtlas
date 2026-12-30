"""Projection zoom lens, 16 elements, 17.07 to 25.6 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.85  # no value depends on it

POSITIONS = {  # d11, d13, d15, d16, d19, d22, d27
    1: (86.686, 1.0, 2.276, 17.353, 2.0, 3.72, 1.736),
    2: (57.331, 13.211, 10.662, 11.766, 2.0, 4.869, 14.932),
    3: (28.833, 29.832, 17.562, 1.158, 8.831, 4.069, 24.487),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 3.013e-06, -8.3465e-10, 5.6258e-13, -1.6591e-16, 5.9818e-20),
    3: (0.0, -3.8775e-06, 4.2422e-10, 3.4767e-12, -4.5355e-15, 2.0993e-18),
}  # fmt: skip


def rows(d11, d13, d15, d16, d19, d22, d27):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (140.037, 5.2, 1.6516),  # 1
        (81.317, 11.37, None),
        (78.755, 2.6, 1.717),
        (26.479, 14.88, None),
        (-49.105, 2.0, 1.497),  # 5
        (68.511, 6.26, None),
        (-98.771, 2.0, 1.744),
        (216.288, 3.78, None),
        (106.384, 2.3, 1.92286),
        (55.801, 12.0, 1.72047),  # 10
        (-50.18, d11, None),
        (77.044, 3.27, 1.57099),
        (148.87, d13, None),
        (58.136, 4.69, 1.69895),
        (-929.556, d15, None),  # 15
        (0.0, d16, None),
        (-509.441, 4.18, 1.51633),
        (-37.43, 1.3, 1.90366),
        (-62.536, d19, None),
        (-272.289, 1.2, 1.90366),  # 20
        (26.043, 6.12, 1.51633),
        (-55.473, d22, None),
        (-25.512, 1.3, 1.90366),
        (103.959, 5.79, 1.51633),
        (-39.92, 1.0, None),  # 25
        (307.279, 8.98, 1.497),
        (-31.148, d27, None),
        (92.899, 5.0, 1.8081),
        (-221.335, 3.4, None),
        (0.0, 38.7, 1.51633),  # 30
        (0.0, 3.43, None),
        (0.0, 19.5, 1.80518),
        (0.0, 7.08, None),  # 33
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
