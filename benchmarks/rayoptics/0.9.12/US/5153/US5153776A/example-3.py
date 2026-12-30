"""Zoom lens, 10 elements, 28.8 to 102.87 mm, f/2.88 to 8.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17, d21
    1: (28.99, 15.14, 6.74),
    2: (19.4, 4.64, 35.37),
    3: (2.1, 1.0, 72.79),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -9.39e-06, -5.3817e-08, -1.7664e-11),
    20: (0.0, -2.079e-06, 3.4889e-08, 1.7625e-12),
}  # fmt: skip


def rows(d6, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (27.9, 1.8, 1.7725),  # 1
        (19.349, 12.16, None),
        (-848.9, 1.4, 1.72916),
        (87.206, 0.43, None),
        (32.332, 2.93, 1.80518),  # 5
        (49.3, d6, None),
        (0.0, 0.5, None),
        (27.313, 3.08, 1.51633),
        (72.0, 0.08, None),
        (21.007, 3.09, 1.51633),  # 10
        (-125.314, 3.91, None),
        (-57.057, 1.21, 1.80518),
        (22.425, 1.0, None),
        (204.738, 3.26, 1.58267),
        (-26.902, 0.2, None),  # 15
        (64.053, 2.6, 1.59551),
        (-47.918, d17, None),
        (-28.996, 3.21, 1.80518),
        (-18.484, 3.42, None),
        (-16.805, 1.5, 1.7725),  # 20
        (270.807, d21, None),  # 21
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
