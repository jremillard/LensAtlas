"""Zoom lens, 15 elements, 18.04 to 84.96 mm, f/2.94 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 0.9  # no value depends on it

POSITIONS = {  # d5, d13, d22, d25, d27, d29
    1: (0.58, 16.27, 2.62, 10.43, 0.58, 11.786292),
    2: (10.81, 6.29, 8.56, 4.39, 0.69, 22.729143),
    3: (20.53, 1.28, 14.47, 3.52, 0.58, 25.731998),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.858338, 5.57146e-06, 6.59697e-08, -9.18752e-10, 8.56606e-12),
    14: (-0.176906, -3.0372e-06, -6.37897e-08, -1.81295e-10, 0.0),
    19: (0.624337, 4.57564e-05, 2.09637e-07, -1.19599e-09, 1.23599e-11),
    28: (0.0, -2.30829e-05, 1.71728e-08, 9.5318e-11, -2.74176e-13),
}  # fmt: skip


def rows(d5, d13, d22, d25, d27, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (119.112, 2.0, 1.94595),  # 1
        (63.888, 6.06, 1.6968),
        (1050.812, 0.15, None),
        (36.88, 5.34, 1.6968),
        (143.627, d5, None),  # 5
        (72.821, 1.16, 1.883),
        (12.77, 5.7, None),
        (-28.799, 1.16, 1.883),
        (63.191, 0.13, None),
        (29.919, 3.12, 1.94595),  # 10
        (-54.899, 2.75, None),
        (-20.92, 0.93, 1.854),
        (-90.252, d13, None),
        (21.679, 3.74, 1.6968),
        (90.714, 0.12, None),  # 15
        (19.575, 7.47, 1.59282),
        (-50.307, 0.12, None),
        (62.201, 0.7, 1.84666),
        (15.943, 0.12, None),
        (15.788, 4.18, 1.48749),  # 20
        (-101.48, 1.16, None),
        (0.0, d22, None),
        (272.154, 0.7, 1.6968),
        (17.4, 2.09, 1.84666),
        (21.457, d25, None),  # 25
        (-22.11, 0.75, 1.58913),
        (-30.237, d27, None),
        (21.727, 4.89, 1.48749),
        (2085.623, d29, None),  # 29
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
