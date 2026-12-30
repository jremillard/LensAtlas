"""Zoom lens, 8 elements, 28.98 to 67.99 mm, f/5.7 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d16
    1: (11.62, 6.284516),
    2: (5.76, 22.71473),
    3: (2.24, 45.90798),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 0.0001582, 1.291e-06, 6.793e-09),
}  # fmt: skip


def rows(d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (57.49, 1.5, 1.62004),  # 1
        (204.61, 1.41, None),
        (-15.75, 1.28, 1.6691),
        (55.37, 2.06, None),
        (54.69, 2.65, 1.48749),  # 5
        (-18.73, 0.19, None),
        (42.69, 0.89, 1.84666),
        (24.85, 3.52, 1.48749),
        (-12.32, 0.7, None),
        (0.0, d10, None),  # 10
        (-53.46, 3.88, 1.58144),
        (-13.66, 1.55, None),
        (-12.67, 1.2, 1.713),
        (-48.46, 2.85, None),
        (-15.53, 1.3, 1.713),  # 15
        (-90.34, d16, None),  # 16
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
