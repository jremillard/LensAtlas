"""Zoom lens, 9 elements, 28.97 to 42.63 mm, f/5.6 to 8.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (12.02, 6.327711),
    2: (9.69, 11.220521),
    3: (2.74, 45.467893),
    4: (6.84, 20.025774),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.0001373, -1.032e-06, 0.0, 0.0),
    15: (0.0, 4.257e-05, 3.731e-07, -3.608e-09, 1.056e-10),
}  # fmt: skip


def rows(d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (45.61, 1.5, 1.6727),  # 1
        (92.81, 1.46, None),
        (-15.82, 1.42, 1.6779),
        (26.99, 0.49, None),
        (24.53, 3.68, 1.58313),  # 5
        (-11.0, 0.3, None),
        (-10.8, 1.02, 1.65844),
        (-19.77, 0.72, None),
        (39.16, 0.89, 1.84666),
        (20.94, 3.47, 1.51633),  # 10
        (-12.91, 0.64, None),
        (0.0, d12, None),
        (-27.35, 3.64, 1.64769),
        (-12.69, 2.05, None),
        (-10.38, 1.2, 1.6691),  # 15
        (-18.04, 1.72, None),
        (-13.27, 1.3, 1.7725),
        (-92.35, d18, None),  # 18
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
