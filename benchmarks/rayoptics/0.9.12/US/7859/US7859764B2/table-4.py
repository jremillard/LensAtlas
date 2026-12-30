"""Zoom lens, 5 elements, 4.25 to 11.68 mm, f/3.35 to 5.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.21  # no value depends on it

POSITIONS = {  # d4, d9
    1: (9.219, 2.51),
    2: (3.033, 6.159),
    3: (0.901, 9.588),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.00134, 0.000304, -1.58e-05, -2.04e-07, 4.16e-08, -8.89e-10),
    2: (0.0, -0.00594, -8.8e-05, 0.000123, -1.73e-05, 6.06e-07, -5.66e-09),
    3: (0.0, -0.00192, -0.000398, 4.43e-05, 4.47e-06, -9.94e-07, 3.82e-08),
    4: (0.0, -0.00125, -0.000506, 9.02e-05, -6.34e-06, 5.21e-08, 4.68e-09),
    6: (0.0, -0.00245, -0.00167, 0.00185, -0.00123, 0.000367, -4.17e-05),
    7: (0.0, 0.0118, -0.000549, -0.000437, 3.16e-05, 4.01e-05, -7.46e-06),
    8: (0.0, 0.00402, -0.000531, 0.00142, -0.00132, 0.000479, -5.54e-05),
    9: (0.0, 0.00451, 0.00124, 0.00158, -0.00118, 0.000328, -6.91e-06),
    10: (0.0, 0.00671, -0.00149, 0.000386, -5.23e-05, 3.41e-06, -8e-08),
    11: (0.0, 0.0104, -0.00206, 0.000445, -4.18e-05, 5.49e-07, 9.29e-08),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-14.169, 0.8, 1.53048),  # 1
        (3.402, 1.646, None),
        (9.74, 1.43, 1.5834),
        (-76.843, d4, None),
        (0.0, 0.0, None),  # 5
        (3.023, 2.368, 1.53048),
        (-3.666, 0.329, None),
        (-6.703, 1.463, 1.80542),
        (5.672, d9, None),
        (11.301, 1.347, 1.5834),  # 10
        (179.687, 2.365, None),
        (0.0, 0.3, 1.5168),
        (0.0, 0.54, None),  # 13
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
