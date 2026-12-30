"""Zoom lens, 8 elements, 6.62 to 19.1 mm, f/2.04 to 2.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 8
EPD = 0.33  # no value depends on it

POSITIONS = {  # d2, d7, d8, d13, d15, d20
    1: (1.0, 17.4769, 8.2911, 3.6636, 2.6597, 0.947742),
    2: (11.1208, 7.3561, 6.0038, 4.3896, 4.221, 0.947748),
    3: (16.9659, 1.511, 1.497, 5.9973, 7.1201, 0.947791),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (0.0, -6.09597e-05, 1.98645e-07, 3.03497e-08, -3.82462e-09, 1.06173e-10),
    14: (0.0, -5.31919e-05, -1.01532e-05, 1.35032e-06, -7.60925e-08, 1.54969e-09),
}  # fmt: skip


def rows(d2, d7, d8, d13, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (40.3034, 5.2797, 1.48915),  # 1
        (0.0, d2, None),
        (20.8569, 1.25, 1.85504),
        (8.8296, 6.8718, None),
        (-27.1565, 1.0, 1.48915),  # 5
        (11.5347, 3.9456, 1.85504),
        (37.719, d7, None),
        (0.0, d8, None),
        (20.0455, 2.6165, 1.57098),
        (-29.3358, 0.2, None),  # 10
        (9.0271, 5.5316, 1.77621),
        (82.0666, 0.9, 1.85504),
        (5.826, d13, None),
        (11.0356, 2.0471, 1.59142),
        (-35.4897, d15, None),  # 15
        (0.0, 0.8, 1.51825),
        (0.0, 1.8, 1.54979),
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51825),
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
