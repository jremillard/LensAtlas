"""Zoom lens, 6 elements, 5.92 to 11.85 mm, f/2.62 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d12, d14, d16
    1: (6.18, 3.24, 1.0, 0.601819),
    2: (4.27, 1.65, 4.49, 0.60869),
    3: (0.5, 0.49, 9.44, 0.582917),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-2.45148, -0.000103381, 1.84803e-05, -1.44811e-06, 3.64019e-08),
    11: (-6.2693, -0.000807681, -0.000645572, -0.00010887, -2.14301e-05),
    12: (2.14224, 0.00116212, -0.000593987, 7.89318e-06, -1.3765e-05),
    14: (2.20048, -0.00268794, -0.000197216, 7.61739e-05, -9.79035e-06),
}  # fmt: skip


def rows(d5, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (14.211, 0.8, 1.696797),  # 1
        (6.127, 2.5, None),
        (0.0, 7.5, 1.49171),
        (0.0, 1.0, 1.49171),
        (-14.152, d5, None),  # 5
        (0.0, 0.7, None),
        (4.089, 1.7, 1.51633),
        (4.539, 0.3, None),
        (15.349, 2.5, 1.84666),
        (6.833, 0.47, None),  # 10
        (5.404, 1.8, 1.583126),
        (-5.275, d12, None),
        (54.937, 0.8, 1.806098),
        (5.259, d14, None),
        (0.0, 0.6, 1.806098),  # 15
        (0.0, d16, None),  # 16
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
