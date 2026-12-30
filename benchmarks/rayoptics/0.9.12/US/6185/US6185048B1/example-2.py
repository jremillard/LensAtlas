"""Zoom lens, 9 elements, 5.33 to 15.45 mm, f/2.79 to 3.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d9, d10, d16, d18
    1: (0.903, 9.247, 3.751, 3.894, 5.518874),
    2: (5.403, 4.746, 2.293, 3.917, 6.952726),
    3: (8.75, 1.4, 0.936, 3.51, 8.716621),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -0.00038188, -5.4534e-06, -5.0916e-07, 1.5222e-08),
    11: (-0.2184, -0.00070868, 2.5182e-05, -3.9567e-06, 1.7645e-07),
}  # fmt: skip


def rows(d4, d9, d10, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (17.5585, 1.2, 1.84666),  # 1
        (12.72, 1.068, None),
        (16.3917, 3.679, 1.6968),
        (-84.4913, d4, None),
        (-48.298, 0.84, 1.7725),  # 5
        (5.3611, 1.827, None),
        (19.9998, 0.6, 1.48749),
        (8.1444, 1.8, 1.84666),
        (18.379, d9, None),
        (0.0, d10, None),  # 10
        (5.9522, 2.3, 1.58913),
        (-23.5594, 0.15, None),
        (8.1391, 1.5, 1.60311),
        (19.5373, 0.1, None),
        (12.8481, 0.7, 1.84666),  # 15
        (4.0598, d16, None),
        (9.9038, 2.1, 1.6968),
        (-33.9009, d18, None),  # 18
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
