"""Zoom lens, 26 elements, 9 to 1080 mm, f/1.85 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 27
EPD = 0.45  # no value depends on it

POSITIONS = {  # d10, d17, d26
    1: (3.13, 297.77, 3.0),
    2: (97.13, 191.44, 15.34),
    3: (141.13, 132.73, 30.04),
    4: (177.16, 57.35, 69.4),
    5: (187.42, 2.03, 114.46),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (-25323.4, -3.38222e-07, -1.1332e-10, 1.04282e-13),
    19: (5225.65, 1.38826e-07, -2.25608e-11, 7.05801e-15),
    25: (-3.20598, -7.86592e-07, -1.94993e-10, 1.40774e-14),
}  # fmt: skip


def rows(d10, d17, d26):
    """Surfaces 1 to 51: radius (0 is flat), thickness, index."""
    return [
        (7000.0, 6.0, 1.834),  # 1
        (357.503, 2.0, None),
        (357.503, 29.4, 1.43387),
        (-501.918, 22.37, None),
        (336.083, 17.77, 1.43387),  # 5
        (66701.633, 0.25, None),
        (269.153, 19.82, 1.43387),
        (4775.593, 0.25, None),
        (180.677, 15.41, 1.43875),
        (368.154, d10, None),  # 10
        (2480.029, 2.0, 2.0033),
        (45.638, 8.92, None),
        (-56.112, 2.0, 1.883),
        (73.053, 8.84, 1.94595),
        (-65.772, 0.6, None),  # 15
        (-65.663, 2.0, 1.883),
        (3965.269, d17, None),
        (99.671, 14.1, 1.56907),
        (-3619.474, 0.2, None),
        (96.176, 13.65, 1.497),  # 20
        (25787.68, 0.2, None),
        (422.158, 2.5, 1.84666),
        (114.219, 18.45, 1.43875),
        (-142.52, 0.2, None),
        (217.708, 4.93, 1.43875),  # 25
        (-3985.731, d26, None),
        (0.0, 8.52, None),
        (-567.828, 1.4, 1.816),
        (31.195, 0.2, None),
        (27.263, 6.22, 1.84666),  # 30
        (102.304, 6.91, None),
        (-60.794, 1.4, 1.883),
        (-66.064, 2.37, None),
        (-45.875, 1.8, 1.755),
        (-1836.601, 1.22, 1.84666),  # 35
        (89.675, 3.03, None),
        (0.0, 14.9, 1.62041),
        (-1476.882, 5.5, None),
        (87.779, 7.61, 1.48749),
        (-48.256, 0.2, None),  # 40
        (-113.704, 1.6, 1.883),
        (75.65, 8.54, 1.48749),
        (-45.265, 0.2, None),
        (242.283, 8.95, 1.56732),
        (-27.834, 1.6, 1.883),  # 45
        (-118.251, 0.2, None),
        (59.75, 6.83, 1.48749),
        (-81.233, 14.0, None),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),  # 50
        (0.0, 12.0, None),  # 51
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
