"""Zoom lens, 17 elements, 36 to 102 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d20, d29
    1: (2.8192, 16.7145, 12.7213, 38.0002),
    2: (14.7415, 9.0918, 8.4218, 46.8973),
    3: (25.5566, 1.9889, 4.7097, 53.9561),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (17.3962, 3.3398e-06, -3.611e-09, 4.8118e-12, 7.6895e-14),
    28: (-15.5378, -2.0376e-06, 7.174e-09, -4.02e-11, 1.0183e-13),
}  # fmt: skip


def rows(d5, d14, d20, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (119.429, 2.5, 1.84666),  # 1
        (60.282, 10.5, 1.64),
        (-349.791, 0.1, None),
        (37.535, 6.0, 1.64),
        (60.595, d5, None),  # 5
        (93.483, 1.5, 1.713),
        (20.563, 6.75, None),
        (-32.214, 1.6, 1.84042),
        (21.178, 3.8, 1.64831),
        (74.709, 0.35, None),  # 10
        (47.636, 6.3, 1.80458),
        (-24.903, 0.3, None),
        (-23.491, 1.5, 1.90265),
        (-141.862, d14, None),
        (64.219, 10.0, 1.5168),  # 15
        (-22.666, 1.6, 1.79631),
        (-67.92, 0.1, None),
        (48.112, 9.0, 1.5168),
        (-37.803, 1.6, 1.90265),
        (-107.302, d20, None),  # 20
        (86.111, 10.0, 1.713),
        (-26.067, 1.8, 1.79631),
        (-52.027, 0.1, None),
        (35.133, 6.0, 1.62041),
        (920.837, 5.05, None),  # 25
        (-49.155, 1.8, 1.84042),
        (36.265, 4.3, None),
        (70.352, 3.6, 1.5168),
        (-481.467, d29, None),  # 29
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
