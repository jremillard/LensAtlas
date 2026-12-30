"""Zoom lens, 15 elements, 24.7 to 107 mm, f/3.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d18, d23, d25
    1: (1.3119, 2.3165, 15.0314, 12.3217, 2.4686, 38.20786),
    2: (9.1922, 4.2264, 5.9225, 8.1563, 3.9232, 63.01065),
    3: (26.8651, 4.7758, 1.2084, 5.5439, 5.4176, 70.88191),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.083e-05, -1.841e-09, -1.003e-10, 3.282e-13),
}  # fmt: skip


def rows(d5, d10, d13, d18, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (86.357, 1.7, 1.80458),  # 1
        (43.966, 7.5, 1.5186),
        (790.942, 0.1, None),
        (37.237, 5.0, 1.7481),
        (92.335, d5, None),  # 5
        (94.977, 1.3, 1.78797),
        (12.884, 5.0, None),
        (-55.179, 2.0, 1.78797),
        (21.41, 4.0, 1.64831),
        (-33.668, d10, None),  # 10
        (-18.911, 1.3, 1.7481),
        (51.636, 2.9, 1.80458),
        (-59.587, d13, None),
        (47.752, 3.2, 1.51835),
        (-38.918, 0.1, None),  # 15
        (26.142, 4.8, 1.51454),
        (-27.534, 1.5, 1.80384),
        (286.264, d18, None),
        (45.814, 4.0, 1.5168),
        (-40.022, 0.5, None),  # 20
        (-586.603, 2.1, 1.79504),
        (15.189, 6.0, 1.61293),
        (-32.548, d23, None),
        (-16.722, 1.5, 1.78797),
        (-30.017, d25, None),  # 25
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
