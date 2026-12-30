"""Zoom lens, 14 elements, 109.16 to 163.74 mm, f/3.6 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d29
    1: (43.99, 187.665219),
    2: (26.95, 216.468008),
    3: (15.58, 245.298809),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.09936, 8.342e-09, -1.715e-11, -1.296e-15, -3.102e-19),
    18: (-2.984, 8.658e-08, 1.153e-11, 4.377e-15, -3.353e-18),
}  # fmt: skip


def rows(d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (536.79, 5.12, 1.51633),  # 1
        (-1536.51, 0.2, None),
        (117.25, 4.5, 1.60311),
        (61.61, 5.95, None),
        (90.81, 13.18, 1.51633),  # 5
        (-427.89, 16.68, None),
        (207.06, 3.0, 1.60311),
        (36.39, 13.51, None),
        (-59.95, 2.8, 1.60311),
        (320.32, 0.2, None),  # 10
        (83.62, 4.96, 1.834),
        (2522.71, d12, None),
        (0.0, 4.3, None),
        (273.13, 5.46, 1.6968),
        (-202.55, 3.87, None),  # 15
        (-59.08, 3.0, 1.7859),
        (-75.05, 0.52, None),
        (114.91, 5.53, 1.51823),
        (-436.85, 15.77, None),
        (-161.3, 2.97, 1.8061),  # 20
        (109.11, 2.02, None),
        (106.68, 8.62, 1.497),
        (-133.59, 0.2, None),
        (287.05, 2.97, 1.834),
        (128.21, 3.4, None),  # 25
        (-3067.63, 5.65, 1.51633),
        (-93.98, 0.13, None),
        (-845.75, 5.64, 1.51633),
        (-102.21, d29, None),  # 29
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
