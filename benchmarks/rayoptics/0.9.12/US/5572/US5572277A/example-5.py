"""Zoom lens, 10 elements, 3.5 to 28 mm, f/1.8 to 2.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.18  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d18, d23
    1: (0.6, 5.9, 5.002, 0.8, 1.54, 1.27054),
    2: (9.95, 3.557, 2.5, 1.796, 3.046, 1.270413),
    3: (17.167, 1.8, 1.5, 3.914, 1.928, 1.269875),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00025526, -5.1982e-06, -1.3089e-07),
    17: (0.0, -0.00076985, -1.2041e-05, 3.4895e-07),
}  # fmt: skip


def rows(d5, d10, d11, d16, d18, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (36.6886, 1.0005, 1.80518),  # 1
        (18.3787, 4.0514, 1.6968),
        (149.9834, 0.15, None),
        (20.6667, 2.6369, 1.6968),
        (57.7017, d5, None),  # 5
        (19.2501, 0.7, 1.72916),
        (3.5182, 2.3195, None),
        (-13.1876, 0.7, 1.48749),
        (4.7252, 1.7239, 1.84666),
        (9.8267, d10, None),  # 10
        (0.0, d11, None),
        (7.2803, 1.6927, 1.66524),
        (30.8941, 0.15, None),
        (10.0308, 0.75, 1.84666),
        (4.9438, 3.5268, 1.48749),  # 15
        (-9.8396, d16, None),
        (8.048, 1.0, 1.51633),
        (13.3792, d18, None),
        (0.0, 1.6, 1.5242),
        (0.0, 2.9, 1.54771),  # 20
        (0.0, 1.2, None),
        (0.0, 0.75, 1.48749),
        (0.0, d23, None),  # 23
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
