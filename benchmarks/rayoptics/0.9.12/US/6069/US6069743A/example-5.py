"""Zoom lens, 9 elements, 5 to 29.98 mm, f/2.8 to 3.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d12, d13, d15, d18, d22
    1: (1.0, 16.078, 3.108, 5.136, 5.328, 2.000154),
    2: (9.218, 7.86, 2.01, 4.621, 6.921, 2.016123),
    3: (15.078, 2.0, 1.0, 5.801, 6.771, 2.019732),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -2.35466e-10, -4.935e-13, -7.16209e-16, 0.0),
    14: (0.0, -0.00024491, 2.5908e-05, -4.1631e-06, 2.4381e-07),
    18: (0.0, 0.00013331, 1.0955e-06, -1.2837e-07, 4.1802e-09),
}  # fmt: skip


def rows(d6, d12, d13, d15, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (84.461, 1.4, 1.84666),  # 1
        (28.944, 5.7, 1.7),
        (-174.426, 0.15, None),
        (22.21669, 0.0, 1001.0),
        (22.21689, 3.6, 1.72916),  # 5
        (67.268, d6, None),
        (53.855, 0.9, 1.72916),
        (8.6, 3.6, None),
        (-22.077, 0.9, 1.72916),
        (7.546, 0.9, None),  # 10
        (9.06, 2.5, 1.84666),
        (29.6, d12, None),
        (0.0, d13, None),
        (11.075, 2.5, 1.48749),
        (-74.788, d15, None),  # 15
        (17.999, 0.9, 1.84666),
        (7.015, 3.3, 1.72916),
        (-21.293, d18, None),
        (0.0, 2.0, 1.54771),
        (0.0, 1.0, None),  # 20
        (0.0, 1.0, 1.51633),
        (0.0, d22, None),  # 22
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
