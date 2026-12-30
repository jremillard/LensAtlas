"""Zoom lens, 10 elements, 1 to 9.71 mm, f/1.85 to 2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d15, d22
    1: (0.17, 3.36, 1.25, 0.947443),
    2: (2.64, 0.48, 0.5, 2.106859),
    3: (3.7, 0.21, 0.94, 0.883031),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (8.39784e-09, -0.0192145, -0.000520848, -0.00012779, -1.84954e-05),
}  # fmt: skip


def rows(d6, d12, d15, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (14.512, 0.25, 1.84666),  # 1
        (5.541, 0.19, None),
        (6.717, 0.83, 1.6968),
        (-37.942, 0.04, None),
        (4.019, 0.83, 1.6968),  # 5
        (17.09, d6, None),
        (13.331, 0.17, 1.7725),
        (1.153, 0.57, None),
        (-2.72, 0.15, 1.72),
        (2.327, 0.21, None),  # 10
        (2.791, 0.47, 1.84666),
        (-37.301, d12, None),
        (0.0, 0.32, None),
        (11.911, 0.64, 1.58313),
        (-2.871, d15, None),  # 15
        (9.392, 0.17, 1.84666),
        (2.315, 0.72, 1.51633),
        (-3.924, 0.21, None),
        (-23.211, 0.51, 1.48749),
        (-2.859, 1.06, None),  # 20
        (0.0, 1.06, 1.51633),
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
