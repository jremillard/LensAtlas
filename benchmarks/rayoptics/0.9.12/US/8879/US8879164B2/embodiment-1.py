"""Zoom lens, 23 elements, 14 to 40 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 30
EPD = 0.7  # no value depends on it

POSITIONS = {  # d17, d24, d29
    1: (2.31, 29.18, 9.32),
    2: (16.93, 21.91, 1.97),
    3: (27.94, 2.34, 10.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.23037e-06, -6.4154e-10, 4.30245e-13, -1.45017e-16, 3.57965e-20),
}  # fmt: skip


def rows(d17, d24, d29):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (98.70007, 2.5, 1.772499),  # 1
        (29.62727, 16.26062, None),
        (64.4291, 2.0, 1.772499),
        (32.65886, 18.0766, None),
        (-52.68987, 2.0, 1.58913),  # 5
        (-270.2292, 1.49474, None),
        (76.4855, 5.60617, 1.92286),
        (243.28386, 4.02023, None),
        (4668.02554, 8.22678, 1.48749),
        (-66.46589, 5.36022, None),  # 10
        (-622.14337, 2.0, 1.84666),
        (47.28994, 12.39326, 1.48749),
        (-122.23105, 0.15, None),
        (118.96805, 11.02578, 1.496999),
        (-58.51414, 0.15, None),  # 15
        (46.98238, 4.59503, 1.772499),
        (114.7683, d17, None),
        (10396.90306, 1.2, 1.754998),
        (25.16697, 4.86194, None),
        (-153.4395, 1.2, 1.496999),  # 20
        (25.42462, 5.07329, 1.784696),
        (-4324.64113, 3.34835, None),
        (-39.81518, 1.2, 1.834),
        (-195.14536, d24, None),
        (142.25721, 2.95792, 1.729157),  # 25
        (-97.37703, 0.2, None),
        (60.7567, 5.0452, 1.496999),
        (-40.26471, 1.4, 1.834),
        (-143.7957, d29, None),
        (0.0, 1.39957, None),  # 30
        (85.08699, 4.36998, 1.761821),
        (-36.74762, 1.5, 1.720467),
        (65.96749, 10.69231, None),
        (112.13875, 1.5, 1.834),
        (41.64594, 5.81919, 1.496999),  # 35
        (-50.62143, 7.77569, None),
        (36.34485, 5.6886, 1.496999),
        (-31.99802, 1.5, 1.834),
        (34.59932, 5.00023, None),
        (40.76716, 6.6481, 1.48749),  # 40
        (-44.04308, 40.0, None),  # 41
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
