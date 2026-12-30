"""Zoom lens, 8 elements, 28.83 to 83.185 mm, f/4.85 to 11.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d16
    1: (2.56, 7.62, 6.8),
    2: (5.98, 4.22, 17.08),
    3: (10.76, 0.47, 44.47),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.311, -0.000327846, 1.20306e-05, -1.48707e-06, 6.31428e-08),
    12: (1.739, 0.000258469, 2.95893e-06, -4.46409e-08, 9.03587e-10),
}  # fmt: skip


def rows(d4, d11, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (12.555, 2.63, 1.72),  # 1
        (37.062, 1.12, None),
        (42.992, 1.0, 1.84666),
        (16.991, d4, None),
        (0.0, 0.64, None),  # 5
        (-10.437, 1.48, 1.755),
        (-30.788, 0.2, None),
        (20.108, 2.41, 1.48749),
        (-20.108, 0.36, None),
        (-78.803, 2.88, 1.56384),  # 10
        (-11.171, d11, None),
        (-13.568, 0.3, 1.52288),
        (-16.864, 2.38, 1.71736),
        (-12.445, 1.6, None),
        (-9.75, 1.28, 1.72916),  # 15
        (-148.857, d16, None),  # 16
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
