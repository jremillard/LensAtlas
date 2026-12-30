"""Zoom lens, 6 elements, 6.25 to 17.19 mm, f/2.9 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d10
    1: (16.96, 6.44),
    2: (10.8, 8.93),
    3: (3.25, 17.34),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.375999, 2.4508838e-05, 0.0010295678, -0.00021404924, -1.0032605e-05, 7.7873474e-06, 1.772572e-07, -2.53584e-07, 2.025085e-08),
    2: (0.1871898, -0.00013637633, 0.0012262327, -0.00039829346, 1.3298525e-05, 8.0117067e-06, 3.0152659e-07, -2.401798e-07, -9.0939892e-09),
    9: (-1.0756257, 0.0, 0.00027158589, 0.0, -7.1240365e-05, 0.0, -8.6191785e-06, 0.0, -2.9501283e-08),
    10: (-4.3388315, 0.0, 0.0035778934, 0.0, -4.5225427e-05, 0.0, -6.2148798e-06, 0.0, -2.3872097e-08),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (189.3226, 1.1, 1.80348),  # 1
        (6.1555, 2.49, None),
        (8.9423, 2.3, 1.92286),
        (14.5373, d4, None),
        (0.0, 0.51, None),  # 5
        (5.9927, 3.21, 1.72),
        (-5.9927, 0.56, 1.6727),
        (7.8606, 0.5, None),
        (5.959, 1.6, 1.50842),
        (7.8215, d10, None),  # 10
        (105.0026, 1.88, 1.50842),
        (-18.0101, 3.66, None),
        (0.0, 1.05, 1.5168),  # 13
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
