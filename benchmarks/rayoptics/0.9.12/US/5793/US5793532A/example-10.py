"""Zoom lens, 5 elements, 25 to 60 mm, f/4.65 to 8.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d8, d10
    1: (11.901, 0.4827, 15.8745, 6.496283),
    2: (9.0591, 1.6529, 11.6577, 19.973039),
    3: (2.9886, 2.3103, 11.292, 32.344807),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 2.0225e-05, 3.4398e-08, 5.2468e-10, 5.367e-12),
    5: (0.0, 0.00010464, 1.762e-07, 4.1271e-08, -1.1513e-09),
    7: (0.0, 9.5017e-06, -1.7549e-06, 1.0616e-07, -2.0023e-09),
    9: (0.0, -1.1953e-05, -2.504e-06, 5.5466e-08, -5.5018e-10),
}  # fmt: skip


def rows(d2, d5, d8, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (-65.9215, 1.32, 1.72916),  # 1
        (40.0853, d2, None),
        (13.1926, 6.109, 1.5927),
        (-13.3895, 1.25, 1.84666),
        (24.063, d5, None),  # 5
        (17.3046, 2.439, 1.60342),
        (-15.5325, 0.8, None),
        (0.0, d8, None),
        (-9.9493, 1.8, 1.72916),
        (-35.8457, d10, None),  # 10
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
