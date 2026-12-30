"""Zoom lens, 12 elements, 24.705 to 101.891 mm, f/3.6 to 5.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d19, d22
    1: (58.2502, 2.7899, 17.19, 37.997135),
    2: (19.3312, 8.1882, 9.5718, 55.195838),
    3: (2.0, 12.0878, 2.0, 98.730792),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.093e-06, 5.745e-09, -9.632e-12, 1.871e-14),
    20: (0.0, -1.008e-05, -1.253e-08, -1.03e-10, 3.724e-13),
}  # fmt: skip


def rows(d6, d13, d19, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (193.5896, 2.0, 1.81584),  # 1
        (27.2849, 7.9573, None),
        (155.4207, 2.0, 1.48749),
        (32.5605, 0.2038, None),
        (30.8988, 5.6593, 1.84666),  # 5
        (54.0189, d6, None),
        (34.5395, 1.1, 1.84666),
        (22.5757, 5.3891, 1.48749),
        (-266.6545, 0.1, None),
        (35.1228, 3.7705, 1.48749),  # 10
        (-22979.976, 0.1, None),
        (40.623, 3.1585, 1.48749),
        (333.551, d13, None),
        (0.0, 1.5, None),
        (-67.0372, 2.5198, 1.84666),  # 15
        (-26.3749, 1.0, 1.51742),
        (115.6416, 0.7411, None),
        (-126.6914, 1.1, 1.81584),
        (72.517, d19, None),
        (806.8021, 1.2, 1.84666),  # 20
        (41.8981, 4.2707, 1.81584),
        (-75.7538, d22, None),  # 22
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
