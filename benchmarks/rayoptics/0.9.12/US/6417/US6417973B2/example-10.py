"""Zoom lens, 8 elements, 5.14 to 14.92 mm, f/2.535 to 4.545. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.26  # no value depends on it

POSITIONS = {  # d7, d13, d15, d20
    1: (13.42993, 3.14297, 1.0, 1.18618),
    2: (3.89672, 4.0, 3.21932, 1.184512),
    3: (1.5, 15.13969, 1.0, 1.172072),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 0.00037332, -4.9736e-06, 3.5436e-07),
    9: (0.0, -0.00021597, 3.7263e-05, -5.1843e-06),
    13: (0.0, 0.0044364, 0.00057596, 1.651e-06),
}  # fmt: skip


def rows(d7, d13, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (7.8483, 0.7, 1.7725),  # 1
        (4.4897, 3.0, None),
        (-23.159, 0.7, 1.7725),
        (17.2403, 0.2, None),
        (11.6625, 2.4, 1.8061),  # 5
        (-23.7103, 0.7, 1.48749),
        (31.9693, d7, None),
        (0.0, 0.8, None),
        (3.9499, 1.9988, 1.8061),
        (6.996, 0.5, 1.84666),  # 10
        (2.9591, 0.4, None),
        (3.2957, 1.5384, 1.6935),
        (6.5982, d13, None),
        (23.1151, 2.4081, 1.48749),
        (-12.5018, d15, None),  # 15
        (0.0, 0.8, 1.51633),
        (0.0, 1.5, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, d20, None),  # 20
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
