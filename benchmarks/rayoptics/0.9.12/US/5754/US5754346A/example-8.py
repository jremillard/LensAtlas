"""Zoom lens, 10 elements, 1 to 7.76 mm, f/1.85 to 2.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d15, d22
    1: (0.17, 3.67, 1.61, 0.881183),
    2: (2.44, 0.73, 0.93, 2.222706),
    3: (3.41, 0.34, 0.98, 1.594437),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (8.70217e-09, -0.0101525, -0.000601863, -3.79022e-05, -6.64041e-06),
}  # fmt: skip


def rows(d6, d12, d15, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (11.653, 0.26, 1.84666),  # 1
        (5.012, 0.29, None),
        (8.979, 0.65, 1.6968),
        (-42.221, 0.04, None),
        (3.99, 0.7, 1.6968),  # 5
        (76.537, d6, None),
        (12.126, 0.17, 1.7725),
        (1.393, 0.47, None),
        (-2.895, 0.15, 1.72),
        (1.78, 0.22, None),  # 10
        (2.323, 0.52, 1.84666),
        (17.726, d12, None),
        (0.0, 0.32, None),
        (5.632, 0.76, 1.58313),
        (-4.605, d15, None),  # 15
        (4.658, 0.17, 1.84666),
        (1.971, 0.73, 1.51633),
        (-4.748, 0.22, None),
        (-188.79, 0.41, 1.48749),
        (-3.969, 1.08, None),  # 20
        (0.0, 1.08, 1.51633),
        (0.0, d22, None),  # 22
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
