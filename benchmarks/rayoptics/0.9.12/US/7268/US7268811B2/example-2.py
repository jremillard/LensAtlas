"""Zoom lens, 9 elements, 28.9 to 101.35 mm, f/3.97 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d14, d18
    1: (3.14, 18.66, 8.13, 39.033242),
    2: (11.78, 9.28, 4.09, 52.611243),
    3: (33.89, 2.61, 0.81, 63.088683),
}

ASPHERES = {  # surface: K, A4, A6, A8
    18: (0.0, 5.92079e-05, 3.34495e-07, -1.04846e-10),
}  # fmt: skip


def rows(d3, d9, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (53.916, 8.19, 1.638539),  # 1
        (-125.371, 2.1, 1.84666),
        (1866.328, d3, None),
        (159.427, 1.4, 1.743198),
        (14.314, 5.32, None),  # 5
        (-62.299, 1.1, 1.712995),
        (29.793, 0.12, None),
        (23.037, 3.45, 1.84666),
        (343.895, d9, None),
        (0.0, 0.4, None),  # 10
        (38.23, 2.5, 1.6779),
        (-47.53, 0.37, None),
        (-31.142, 1.0, 1.805181),
        (-490.413, d14, None),
        (17.86, 4.31, 1.48749),  # 15
        (-59.415, 9.49, None),
        (-22.638, 1.8, 1.58306),
        (-37.897, d18, None),  # 18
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
