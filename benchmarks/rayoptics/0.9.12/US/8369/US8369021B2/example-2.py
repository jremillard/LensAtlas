"""Zoom lens, 10 elements, 8 to 24 mm, f/3.3 to 5.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.4  # no value depends on it

POSITIONS = {  # d8, d17, d21
    1: (25.18977, 4.90615, 5.000095),
    2: (6.77854, 12.96628, 5.000224),
    3: (0.64146, 21.0264, 5.000454),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-1.0005, 3.3262e-05, -1.3986e-06, 6.6882e-08, 1.1377e-10),
    17: (-154.5916, 4.176e-05, 4.396e-06, -1.8593e-08, -2.2389e-10),
}  # fmt: skip


def rows(d8, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (115.9747, 2.0, 1.64),  # 1
        (-68.982, 0.1, None),
        (100.0798, 1.0, 1.835),
        (8.8788, 3.2, None),
        (-99.6193, 1.0, 1.5168),  # 5
        (26.1734, 0.6, None),
        (14.2994, 2.0, 1.84666),
        (36.0022, d8, None),
        (0.0, 1.0, None),
        (19.556, 1.594, 1.6968),  # 10
        (35.4609, 1.0, None),
        (10.0466, 2.0, 1.603),
        (-55.2194, 1.0, 1.90366),
        (24.6419, 3.7407, None),
        (17.1346, 3.0, 1.49782),  # 15
        (-18.8985, 1.0, 1.8061),
        (-49.4502, d17, None),
        (24.8074, 2.6, 1.48749),
        (31.8764, 2.1868, None),
        (0.0, 3.26, 1.5168),  # 20
        (0.0, d21, None),  # 21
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
