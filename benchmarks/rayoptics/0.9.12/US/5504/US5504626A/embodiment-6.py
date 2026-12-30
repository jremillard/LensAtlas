"""Zoom lens, 12 elements, 29 to 106.1 mm, f/4.6 to 5.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d9, d14, d18, d22
    1: (29.8936, 19.0902, 2.4, 17.4007, 39.519486),
    2: (6.248, 10.5626, 5.8112, 9.653, 60.255333),
    3: (1.3, 1.1398, 11.1709, 1.8, 93.830923),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    20: (0.0, 1.7523e-05, 3.8813e-09, 6.013e-10, -2.7031e-12, -3.123e-15),
}  # fmt: skip


def rows(d6, d9, d14, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (156.4009, 2.0, 1.7725),  # 1
        (28.3099, 6.357, None),
        (-1741.7009, 1.8, 1.72916),
        (44.611, 0.15, None),
        (35.2409, 4.4, 1.80518),  # 5
        (122.9933, d6, None),
        (91.8836, 1.7, 1.50137),
        (32.9729, 2.2, 1.59551),
        (45.9615, d9, None),
        (45.45, 1.5, 1.84666),  # 10
        (21.1952, 6.5, 1.713),
        (-93.3673, 0.15, None),
        (24.0892, 4.85, 1.48749),
        (2165.9834, d14, None),
        (0.0, 1.2, None),  # 15
        (-103.6729, 3.5, 1.80518),
        (-17.5111, 1.4, 1.762),
        (41.545, d18, None),
        (94.5278, 4.0, 1.56873),
        (-44.4293, 0.15, None),  # 20
        (-106.8472, 1.6, 1.80518),
        (225.3169, d22, None),  # 22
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
