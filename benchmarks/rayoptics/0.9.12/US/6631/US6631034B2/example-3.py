"""Zoom lens, 14 elements, 14.36 to 139.5 mm, f/3.54 to 4.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.72  # no value depends on it

POSITIONS = {  # d5, d13, d17, d20, d25
    1: (0.97, 15.4, 1.0, 20.224, 36.514625),
    2: (15.778, 5.171, 14.747, 5.799, 51.842786),
    3: (40.0, 1.21, 32.0, 1.792, 33.452412),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.9362e-05, -1.3687e-08, 3.7527e-10, 0.0),
    8: (0.0, -6.28e-07, 1.2118e-07, -7.9695e-09, 6.1511e-11),
    15: (0.0, -3.9638e-05, 1.1506e-07, -2.7496e-10, 4.445e-12),
    24: (0.0, -1.1293e-05, 6.9776e-09, -3.6914e-11, 1.4997e-13),
    25: (0.0, 8.188e-06, 9.6575e-09, -7.6566e-11, 2.551e-13),
}  # fmt: skip


def rows(d5, d13, d17, d20, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (71.732, 1.6, 1.80518),  # 1
        (47.237, 8.9, 1.48749),
        (-398.817, 0.11, None),
        (42.021, 5.35, 1.497),
        (149.196, d5, None),  # 5
        (-147.617, 0.9, 1.7725),
        (16.774, 5.378, None),
        (-22.211, 0.7, 1.6968),
        (-48.234, 0.1, None),
        (69.838, 2.77, 1.84666),  # 10
        (-38.51, 1.277, None),
        (-17.468, 0.7, 1.72916),
        (-2365.754, d13, None),
        (0.0, 0.6, None),
        (27.369, 4.6, 1.48749),  # 15
        (-13.171, 0.65, 1.6398),
        (-19.067, d17, None),
        (-37.48, 1.95, 1.84666),
        (-17.868, 0.7, 1.7725),
        (131.487, d20, None),  # 20
        (63.502, 7.0, 1.6968),
        (-21.414, 2.773, 1.72825),
        (176.117, 1.253, None),
        (35.052, 7.35, 1.497),
        (-30.067, d25, None),  # 25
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
