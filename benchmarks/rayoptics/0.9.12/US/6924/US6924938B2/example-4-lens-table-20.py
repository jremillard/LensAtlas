"""Zoom lens, 12 elements, 7.7 to 33.113 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.38  # no value depends on it

POSITIONS = {  # d5, d10, d13, d19, d21, d25
    1: (1.0, 12.913, 7.359, 1.656, 2.268, 3.076205),
    2: (6.989, 6.905, 3.623, 3.915, 3.363, 3.464052),
    3: (12.816, 1.077, 1.0, 4.68, 4.721, 3.927513),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.251, -2.763e-06, -6.163e-09, -1.076e-10, 3.02e-13),
    6: (969.687, 5.595e-05, -3.115e-07, -4.985e-09, 1.574e-12),
    12: (-2.608, 8.857e-05, -2.893e-06, 1.041e-07, -2.967e-09),
    14: (-1.71, -9.767e-05, 8.163e-07, -4.625e-08, 7.683e-10),
    20: (-0.634, 1.945e-05, -1.746e-06, 1.143e-07, -9.014e-10),
}  # fmt: skip


def rows(d5, d10, d13, d19, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (34.036, 1.2, 1.84666),  # 1
        (19.769, 1.966, 1.62041),
        (30.362, 0.1, None),
        (17.339, 3.019, 1.72916),
        (195.185, d5, None),  # 5
        (230.407, 0.8, 1.834),
        (6.777, 2.937, None),
        (-19.058, 0.8, 1.48749),
        (8.914, 1.92, 1.80518),
        (54.357, d10, None),  # 10
        (0.0, 1.0, None),
        (12.162, 1.361, 1.48749),
        (58.506, d13, None),
        (11.347, 2.84, 1.48749),
        (-16.632, 0.798, None),  # 15
        (14.766, 0.8, 1.923),
        (8.792, 2.289, 1.487),
        (20.0, 1.239, 1.603),
        (7.317, d19, None),
        (9.728, 3.929, 1.48749),  # 20
        (36.166, d21, None),
        (0.0, 0.927, 1.54892),
        (0.0, 0.8, None),
        (0.0, 0.5, 1.5),
        (0.0, d25, None),  # 25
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
