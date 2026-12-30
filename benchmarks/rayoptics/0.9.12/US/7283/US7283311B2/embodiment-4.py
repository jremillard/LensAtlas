"""Zoom lens, 16 elements, 16.48 to 131 mm, f/3.5 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.82  # no value depends on it

POSITIONS = {  # d6, d15, d23, d29
    1: (2.2, 27.12, 4.25, 39.43238),
    2: (32.6, 10.32, 2.21, 63.462741),
    3: (60.96, 3.06, 1.49, 76.47522),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 2.5348e-05, -5.3825e-08, 5.824e-11),
    18: (0.0, -1.806e-06, 0.0, 0.0),
    26: (0.0, -4.1047e-05, -7.1683e-08, -6.7512e-10),
}  # fmt: skip


def rows(d6, d15, d23, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (141.414, 2.2, 1.84666),  # 1
        (76.12, 0.34, None),
        (78.986, 7.7, 1.497),
        (-8737.731, 0.2, None),
        (62.495, 6.1, 1.7725),  # 5
        (166.603, d6, None),
        (182.863, 0.1, 1.527),
        (82.725, 1.25, 1.83481),
        (12.408, 7.23, None),
        (-33.422, 1.4, 1.83481),  # 10
        (78.062, 0.11, None),
        (35.441, 4.77, 1.84666),
        (-29.134, 0.63, None),
        (-24.425, 1.91, 1.78049),
        (-113.666, d15, None),  # 15
        (18.742, 3.92, 1.48749),
        (-52.119, 0.5, None),
        (25.791, 3.35, 1.48751),
        (-27.003, 1.2, 1.834),
        (121.37, 0.8, None),  # 20
        (-51.087, 2.38, 1.75795),
        (-15.098, 1.0, 1.80399),
        (94.184, d23, None),
        (47.419, 5.13, 1.497),
        (-22.856, 0.5, None),  # 25
        (712.144, 2.26, 1.58014),
        (-39.605, 0.0, None),
        (-40.788, 1.0, 1.84699),
        (-556.426, d29, None),  # 29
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
