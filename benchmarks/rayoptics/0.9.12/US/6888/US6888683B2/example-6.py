"""Zoom lens, 8 elements, 6.76 to 19.09 mm, f/2.88 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.34  # no value depends on it

POSITIONS = {  # d4, d10, d13, d17
    1: (18.47, 3.57, 2.08, 3.049742),
    2: (6.45, 3.25, 9.63, 3.052412),
    3: (2.34, 3.29, 16.82, 3.06535),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.50011, 0.000534016, -7.35171e-07, -3.40652e-09, -1.3786e-10),
    8: (-0.304524, 4.53886e-05, 1.51254e-06, -2.49007e-08, -5.02936e-09),
}  # fmt: skip


def rows(d4, d10, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (113.018, 1.5, 1.80238),  # 1
        (5.744, 1.97, None),
        (10.228, 2.7, 1.846659),
        (33.176, d4, None),
        (0.0, 0.8, None),  # 5
        (15.337, 1.3, 1.696797),
        (-78.663, 0.2, None),
        (6.997, 2.86, 1.7433),
        (-13.532, 0.7, 1.749497),
        (5.016, d10, None),  # 10
        (18.343, 0.6, 1.846659),
        (9.017, 2.0, 1.563839),
        (-47.741, d13, None),
        (21.0, 1.65, 1.6727),
        (-135.884, 1.5, None),  # 15
        (0.0, 3.1, 1.51633),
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
