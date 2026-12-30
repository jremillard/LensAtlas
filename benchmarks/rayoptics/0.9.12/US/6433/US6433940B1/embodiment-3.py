"""Zoom lens, 11 elements, 39.319 to 164.382 mm, f/4.96 to 13.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d20
    1: (3.67961, 12.41653, 8.28699),
    2: (12.53299, 5.81695, 30.86803),
    3: (19.66716, 1.3335, 73.06844),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.0859, 7.1654e-05, 2.9034e-07, -2.2409e-09, -1.9366e-10),
    14: (-5.0472, 3.2262e-05, 9.5888e-08, -1.3521e-09, 1.507e-11),
}  # fmt: skip


def rows(d4, d13, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-36.1894, 1.2, 1.84666),  # 1
        (-54.2948, 0.2, None),
        (25.5904, 2.4505, 1.497),
        (-130.0396, d4, None),
        (0.0, 2.0, None),  # 5
        (-16.8396, 1.0, 1.7725),
        (8.7377, 3.3498, 1.69895),
        (-74.7437, 0.2, None),
        (29.0957, 3.1237, 1.58913),
        (-19.2788, 0.7122, None),  # 10
        (-26.7824, 1.0, 1.80518),
        (26.7824, 3.63, 1.6968),
        (-14.7035, d13, None),
        (-38.5269, 0.25, 1.53416),
        (-47.6601, 1.3, 1.7725),  # 15
        (47.6601, 0.1, None),
        (33.77, 3.559, 1.80518),
        (-183.6194, 4.5556, None),
        (-14.6445, 1.5, 1.6968),
        (-471.5265, d20, None),  # 20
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
