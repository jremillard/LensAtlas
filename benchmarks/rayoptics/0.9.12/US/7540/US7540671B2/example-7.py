"""Zoom lens, 6 elements, 4.4 to 13.2 mm, f/2.8 to 4.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.22  # no value depends on it

POSITIONS = {  # d2, d5, d6, d10, d12, d14
    1: (0.21, 4.45, 1.86, 0.36, 3.24, 0.715066),
    2: (1.63, 1.68, 1.55, 1.53, 3.73, 0.679135),
    3: (3.0, 0.16, 0.1, 2.25, 4.61, 0.697641),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.000390951, -1.51396e-05, -1.67063e-07, 0.0),
    3: (-8.941, -0.00225798, 0.000184228, -6.78364e-06, 0.0),
    7: (0.149, -0.00576087, -0.000303438, -0.000186281, 1.78319e-05),
    10: (-0.789, 0.0146423, 0.00170602, -0.000102432, 0.0),
    11: (-1.302, 0.0014275, 3.40229e-05, -3.10139e-06, 0.0),
}  # fmt: skip


def rows(d2, d5, d6, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (16.444, 1.11, 1.497),  # 1
        (-10.268, d2, None),
        (-6.588, 0.6, 1.816),
        (4.66, 0.81, 1.84666),
        (10.739, d5, None),  # 5
        (0.0, d6, None),
        (2.889, 1.73, 1.72916),
        (-6.939, 0.1, None),
        (-296.907, 1.0, 1.84666),
        (2.764, d10, None),  # 10
        (10.958, 0.69, 1.84666),
        (-38.512, d12, None),
        (0.0, 0.5, 1.51633),
        (0.0, d14, None),  # 14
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
