"""Zoom lens, 17 elements, 29 to 203.95 mm, f/4.1 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d22, d30
    1: (1.81, 18.74, 1.31, 11.53, 39.42096),
    2: (14.28, 13.74, 2.68, 8.48, 47.188505),
    3: (35.54, 1.5, 6.38, 1.49, 63.001504),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, -2.437779e-05, -4.643977e-08, -2.391433e-11, 0.0),
    27: (0.0, -1.8986e-07, -6.740544e-08, 2.211968e-10, -3.578065e-12),
}  # fmt: skip


def rows(d5, d13, d19, d22, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (132.53, 2.0, 1.84666),  # 1
        (57.307, 9.0, 1.618),
        (-408.28, 0.12, None),
        (44.684, 5.5, 1.713),
        (124.471, d5, None),  # 5
        (131.226, 1.2, 1.726),
        (14.298, 5.8, None),
        (-39.85, 1.1, 1.804),
        (51.144, 0.1, None),
        (25.296, 4.6, 1.84666),  # 10
        (-34.838, 0.71, None),
        (-26.253, 1.1, 1.883),
        (60.063, d13, None),
        (0.0, 0.0, None),
        (21.965, 1.15, 1.84666),  # 15
        (14.777, 4.47, 1.62299),
        (-165.447, 0.12, None),
        (35.972, 3.31, 1.49782),
        (-40.25, d19, None),
        (-47.841, 3.3, 1.834),  # 20
        (-11.881, 1.1, 1.804),
        (70.329, d22, None),
        (86.446, 3.86, 1.6968),
        (-25.158, 1.2, 1.84666),
        (-38.099, 0.18, None),  # 25
        (90.733, 4.0, 1.48749),
        (-26.959, 0.03, None),
        (-32.312, 5.68, 1.57501),
        (-12.456, 1.2, 1.804),
        (500.382, d30, None),  # 30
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
