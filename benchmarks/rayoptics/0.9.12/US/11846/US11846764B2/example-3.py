"""Zoom lens, 16 elements, 33.613 to 64.071 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d7, d10, d21, d24
    1: (1.926, 16.47, 30.782, 3.544, 16.886),
    2: (21.352, 9.584, 16.672, 5.306, 16.694),
    3: (36.146, 4.224, 2.199, 6.393, 20.648),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -3.5961e-06, 2.9811e-09, -1.436e-12, -8.3685e-16),
    12: (0.0, 2.2997e-06, 4.6753e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d7, d10, d21, d24):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (101.807, 9.145, 1.58913),  # 1
        (-1261.681, d2, None),
        (955.511, 2.101, 1.8061),
        (35.732, 9.244, None),
        (-286.128, 1.851, 1.68893),  # 5
        (34.704, 5.507, 2.001),
        (99.749, d7, None),
        (317.133, 1.72, 1.48749),
        (47.002, 5.021, 1.84666),
        (455.88, d10, None),  # 10
        (244.645, 4.611, 1.58313),
        (-83.754, 3.151, None),
        (0.0, 6.952, None),
        (-44.906, 1.969, 1.64769),
        (124.483, 8.78, 1.497),  # 15
        (-49.727, 0.197, None),
        (256.443, 8.112, 1.59282),
        (-52.284, 0.197, None),
        (88.222, 1.969, 1.71736),
        (30.942, 11.872, 1.59282),  # 20
        (-107.803, d21, None),
        (519.548, 2.733, 1.84666),
        (-131.294, 1.195, 1.58144),
        (25.935, d24, None),
        (44.571, 6.956, 1.8061),  # 25
        (-51.731, 2.065, None),
        (-48.333, 1.444, 1.65844),
        (71.489, 22.9, None),  # 28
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
