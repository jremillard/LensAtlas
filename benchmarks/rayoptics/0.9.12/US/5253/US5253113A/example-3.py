"""Zoom lens, 12 elements, 5.15 to 14.55 mm, f/1.6 to 2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d7, d12, d16, d21, d23
    1: (12.92, 14.68, 2.74, 14.8, 2.0, 10.675564),
    2: (19.33, 1.67, 9.35, 6.79, 10.01, 10.685812),
    3: (15.02, 1.57, 13.75, 1.45, 15.35, 10.708446),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.541e-05, 5.353e-08, -4.13e-10, 2.303e-12),
}  # fmt: skip


def rows(d4, d7, d12, d16, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (22.41, 1.7, 1.7725),  # 1
        (12.85, 6.56, None),
        (30.99, 1.5, 1.7725),
        (16.82, d4, None),
        (-15.72, 0.8, 1.7725),  # 5
        (16.39, 2.5, 1.84666),
        (-100.96, d7, None),
        (80.74, 0.8, 1.84666),
        (13.92, 4.2, 1.53172),
        (-33.87, 0.15, None),  # 10
        (22.34, 3.5, 1.6968),
        (-44.73, d12, None),
        (0.0, 2.2, None),
        (-47.16, 0.8, 1.7725),
        (12.03, 2.8, 1.76182),  # 15
        (27.14, d16, None),
        (35.49, 3.4, 1.6968),
        (-26.64, 0.15, None),
        (21.43, 5.2, 1.60311),
        (-16.52, 0.8, 1.84666),  # 20
        (373.22, d21, None),
        (0.0, 6.0, 1.51633),
        (0.0, d23, None),  # 23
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
