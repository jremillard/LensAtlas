"""Zoom projection lens, 15 elements, 30.3 to 54.69 mm, f/2 to 2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it
DISTANCE = 3000.0  # of the object

POSITIONS = {  # d10, d12, d14, d19, d27, d33
    1: (24.499, 15.3, 27.184, 17.017, 7.504, 12.279),
    2: (23.594, 39.11, 3.853, 7.348, 17.599, 12.279),
    3: (0.1, 56.672, 1.54, 1.446, 31.746, 12.279),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 7.46882e-06, -1.12872e-08, 5.00633e-11, -8.91599e-14, 8.60078e-17),
    6: (0.0, 1.27945e-06, -1.51452e-08, 5.04442e-11, -9.98777e-14, 9.16003e-17),
}  # fmt: skip


def rows(d10, d12, d14, d19, d27, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (40.71396, 5.0, 1.84666),  # 1
        (27.24947, 9.903, None),
        (47.95901, 5.0, 1.84666),
        (36.76322, 5.853, None),
        (154.57588, 3.2, 1.52996),  # 5
        (46.9676, 12.113, None),
        (-29.52063, 4.078, 1.48749),
        (-45.65684, 0.1, None),
        (802.59611, 6.557, 1.834),
        (-71.32216, d10, None),  # 10
        (76.3778, 6.082, 1.7859),
        (-13593.54213, d12, None),
        (-184.14534, 2.0, 1.744),
        (73.89113, d14, None),
        (0.0, 0.1, None),  # 15
        (86.03465, 2.0, 1.801),
        (25.50964, 6.788, 1.84666),
        (851.08817, 4.403, None),
        (0.0, d19, None),
        (-75.66415, 2.0, 1.80518),  # 20
        (39.0173, 8.191, 1.603),
        (-41.19494, 2.553, None),
        (-30.85771, 2.0, 1.68893),
        (97.10162, 7.373, 1.48749),
        (-48.56306, 0.1, None),  # 25
        (166.33508, 8.214, 1.497),
        (-45.42346, d27, None),
        (80.58398, 4.888, 1.84666),
        (1509.76105, 2.5, None),
        (0.0, 43.0, 1.5168),  # 30
        (0.0, 5.0, None),
        (0.0, 23.0, 1.80518),
        (0.0, d33, None),  # 33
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
lens = build(table, distance=DISTANCE)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["bf_3"] = focus(lens)
print(json.dumps(out))
