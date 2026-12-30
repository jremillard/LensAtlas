"""Zoom lens, 5 elements, 5.5 to 10.96 mm, f/2.8 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.28  # no value depends on it

POSITIONS = {  # d6, d10, d12
    1: (1.82, 0.39, 0.710991),
    2: (0.81, 2.92, 0.723939),
    3: (0.1, 6.55, 0.639102),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.0051889, 0.00643068, 0.00208572, 0.0),
    3: (-1.389, -0.000333499, 0.00527759, 0.00205797, 0.0),
    6: (-0.816, -0.00204253, -0.00118792, 0.000309456, -7.24211e-05),
    9: (-3.385, -0.0165664, 0.00145807, -8.20014e-05, 0.0),
}  # fmt: skip


def rows(d6, d10, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.61, None),  # 1
        (-2.48, 0.6, 1.497),
        (-2.82, 0.63, None),
        (8.606, 0.6, 1.68893),
        (2.625, 1.24, 1.58913),  # 5
        (-2.953, d6, None),
        (-7.436, 0.63, 1.84666),
        (-4.115, 0.73, None),
        (-2.736, 0.6, 1.8061),
        (26.678, d10, None),  # 10
        (0.0, 0.5, 1.51633),
        (0.0, d12, None),  # 12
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
