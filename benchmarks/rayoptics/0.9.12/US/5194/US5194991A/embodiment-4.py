"""Zoom lens, 13 elements, 30.28 to 77.75 mm, f/4.65 to 6.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d21, d27
    1: (1.83, 14.06, 7.239652),
    2: (18.85, 0.25, 45.81367),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -4.1714e-06, 4.2167e-08, 9.213e-10, 1.7517e-11),
    26: (0.0, 8.3684e-06, 7.453e-08, -4.143e-10, 3.2416e-12),
}  # fmt: skip


def rows(d6, d21, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (213.866, 1.4, 1.834),  # 1
        (23.802, 0.644, None),
        (24.368, 4.925, 1.603),
        (138.748, 0.202, None),
        (33.25, 4.8, 1.56013),  # 5
        (-97.172, d6, None),
        (-18.441, 1.4, 1.795),
        (29.933, 0.55, None),
        (27.842, 2.5, 1.80518),
        (-74.08, 0.497, None),  # 10
        (-71.028, 1.4, 1.6968),
        (-75.082, 1.0, None),
        (0.0, 1.0, None),
        (-89.766, 2.25, 1.5927),
        (-18.567, 0.2, None),  # 15
        (48.14, 2.5, 1.71285),
        (-28.862, 0.883, None),
        (-12.9, 1.25, 1.74077),
        (30.695, 0.354, None),
        (34.411, 3.25, 1.603),  # 20
        (-13.25, d21, None),
        (-31.731, 2.35, 1.80518),
        (-20.093, 0.15, None),
        (-35.315, 1.14, 1.735),
        (-40.911, 4.06, None),  # 25
        (-15.179, 1.1, 1.72916),
        (641.494, d27, None),  # 27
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
print(json.dumps(out))
