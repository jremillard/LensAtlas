"""Zoom lens, 8 elements, 1 to 3 mm, f/3.23 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d15, d17
    1: (3.06, 0.74, 0.8, 0.21438),
    2: (1.19, 2.25, 0.61, 0.217063),
    3: (0.4, 3.4, 0.78, 0.213925),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.171792, -0.10382, -0.110914, -0.170712, -0.119265),
}  # fmt: skip


def rows(d6, d12, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (11.353, 0.15, 1.48749),  # 1
        (1.953, 0.49, None),
        (-3.809, 0.15, 1.51633),
        (2.862, 0.28, None),
        (2.969, 0.33, 1.84666),  # 5
        (5.113, d6, None),
        (0.0, 0.13, None),
        (0.855, 0.4, 1.7433),
        (1.879, 0.09, 1.805181),
        (0.772, 0.14, None),  # 10
        (2.655, 0.25, 1.772499),
        (-4.791, d12, None),
        (15.428, 0.3, 1.696797),
        (-2.134, 0.09, 1.805181),
        (-3.823, d15, None),  # 15
        (0.0, 0.55, 1.51633),
        (0.0, d17, None),  # 17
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
