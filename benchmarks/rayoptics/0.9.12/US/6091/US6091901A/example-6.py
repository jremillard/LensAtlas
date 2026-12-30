"""Zoom lens, 8 elements, 29.66 to 139.68 mm, f/4.6 to 13.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14, d16
    1: (1.8, 3.0, 14.47, 5.991334),
    2: (26.3, 12.75, 2.0, 67.231133),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (12.09, -0.00013174, -2.1766e-06, 1.0281e-07, -3.5045e-09),
    14: (0.0, 6.0926e-05, 1.7072e-07, -2.4472e-09, 1.7178e-10),
    16: (0.0, -6.647e-05, 1.9625e-07, -6.5471e-10, 6.6215e-13),
}  # fmt: skip


def rows(d4, d10, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-191.725, 1.2, 1.65594),  # 1
        (18.801, 0.62, None),
        (19.693, 5.0, 1.66504),
        (-98.734, d4, None),
        (-138.728, 1.0, 1.881),  # 5
        (28.689, 1.82, 1.847),
        (215.111, 0.87, None),
        (15.872, 2.14, 1.59713),
        (138.822, 0.59, None),
        (0.0, d10, None),  # 10
        (-37.461, 1.0, 1.85129),
        (51.051, 2.12, None),
        (47.923, 5.0, 1.487),
        (-9.497, d14, None),
        (-13.076, 1.75, 1.68266),  # 15
        (102.808, d16, None),  # 16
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
print(json.dumps(out))
