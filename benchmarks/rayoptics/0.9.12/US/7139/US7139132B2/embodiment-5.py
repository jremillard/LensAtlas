"""Zoom lens, 5 elements, 5.93 to 11.35 mm, f/2.88 to 4.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9, d11, d13
    1: (10.05, 2.25, 5.32, 0.425144),
    2: (5.26, 4.18, 5.69, 0.435489),
    3: (1.87, 4.62, 7.55, 0.443852),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.09577, 0.00270515, -7.40449e-05, 2.20971e-06, -4.78643e-08),
    6: (-0.29931, -0.000408483, 4.81758e-05, -1.81425e-05, 7.96952e-07),
    9: (0.0, 0.00398465, 0.00115012, -0.00025351, 5.47141e-05),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (85.653, 1.2, 1.85),  # 1
        (3.885, 1.45, None),
        (8.129, 1.5, 2.0033),
        (40.496, d4, None),
        (0.0, 0.7, None),  # 5
        (3.289, 2.3, 1.48749),
        (-13.772, 0.2, None),
        (14.24, 0.9, 1.8331),
        (4.634, d9, None),
        (145.438, 1.3, 1.48749),  # 10
        (-17.455, d11, None),
        (0.0, 1.5, 1.51633),
        (0.0, d13, None),  # 13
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
