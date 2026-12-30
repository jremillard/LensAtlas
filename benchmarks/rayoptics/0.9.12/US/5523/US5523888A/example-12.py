"""Zoom lens, 11 elements, 28.8 to 101.37 mm, f/4.6 to 9.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8, d15, d21
    1: (11.14, 1.05, 9.05, 7.507625),
    2: (8.25, 4.32, 3.33, 26.728852),
    3: (0.81, 7.17, 0.82, 54.551375),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (4.913, -0.0001102, -9.315e-07, -7.563e-09),
    14: (1.189, 2.333e-05, 2.482e-07, 4.317e-10),
}  # fmt: skip


def rows(d5, d8, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (-573.58, 2.2, 1.5927),  # 1
        (-52.1, 0.8, None),
        (-33.07, 1.2, 1.8348),
        (29.9, 2.5, 1.84665),
        (959.06, d5, None),  # 5
        (18.95, 0.9, 1.84665),
        (13.05, 3.8, 1.48749),
        (-30.77, d8, None),
        (0.0, 3.43, None),
        (-23.97, 1.13, 1.80518),  # 10
        (-81.04, 0.37, None),
        (-43.64, 6.83, 1.69679),
        (-12.52, 0.2, None),
        (-19.81, 2.5, 1.58312),
        (-16.6, d15, None),  # 15
        (-30.85, 2.7, 1.8081),
        (-19.09, 1.18, None),
        (-31.69, 1.3, 1.77249),
        (-98.62, 3.84, None),
        (-16.03, 1.5, 1.77249),  # 20
        (142.27, d21, None),  # 21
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
