"""Zoom lens, 4 elements, 2 to 4 mm, f/2.8 to 4.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.1  # no value depends on it

POSITIONS = {  # d2, d7, d11
    1: (1.89, 0.3, 0.5038996),
    2: (0.44, 1.74, 0.5139259),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0035237, 0.0, 0.0),
    4: (0.0, -0.045808, 0.20903, -0.36172),
    5: (0.0, 0.35063, 0.0, 0.65559),
    8: (0.0, 0.0080078, 0.0081083, 0.0),
    9: (0.0, 0.01061, 0.007098, 0.0),
}  # fmt: skip


def rows(d2, d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (132.171, 0.7, 1.49176),  # 1
        (1.641, d2, None),
        (0.0, 0.2, None),
        (0.944, 1.01, 1.48749),
        (-10.097, 0.16, None),  # 5
        (12.304, 0.7, 1.62004),
        (2.253, d7, None),
        (16.346, 0.94, 1.49176),
        (-3.851, 0.1, None),
        (0.0, 0.5, 1.51633),  # 10
        (0.0, d11, None),  # 11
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
