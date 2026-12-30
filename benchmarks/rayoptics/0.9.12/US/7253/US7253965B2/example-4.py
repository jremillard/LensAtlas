"""Zoom lens, 18 elements, 18.5 to 194.45 mm, f/3.52 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d14, d24, d31
    1: (2.4, 29.3, 10.0, 38.113999),
    2: (38.0, 11.0, 3.6, 66.228871),
    3: (60.56391, 1.5, 2.0, 78.566955),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.1028e-05, -3.5625e-08, 1.0212e-10, -1.6096e-13),
    21: (-0.9163, 7.6269e-06, 0.0, 0.0, 0.0),
    25: (-23.2603, -1.2441e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d14, d24, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (140.0, 2.0, 1.85026),  # 1
        (66.3969, 8.7, 1.49782),
        (-405.83, 0.1, None),
        (59.5278, 6.1, 1.603),
        (264.8699, d5, None),  # 5
        (500.0, 0.2, 1.55389),
        (300.0, 1.2, 1.816),
        (15.0345, 5.9, None),
        (-52.6734, 1.2, 1.816),
        (45.9439, 0.1, None),  # 10
        (30.0, 4.6, 1.84666),
        (-50.4359, 1.0, None),
        (-28.5856, 1.0, 1.755),
        (-185.8275, d14, None),
        (0.0, 0.5, None),  # 15
        (34.775, 3.0, 1.64),
        (-37.3372, 0.1, None),
        (29.187, 3.6, 1.49782),
        (-24.954, 1.0, 1.85026),
        (197.2081, 3.0, None),  # 20
        (-43.6102, 0.05, 1.55389),
        (-43.6102, 1.0, 1.7725),
        (25.2115, 1.8, 1.80518),
        (92.1796, d24, None),
        (80.0, 4.0, 1.6779),  # 25
        (-32.0531, 1.5, None),
        (80.0, 3.6, 1.49782),
        (-40.0, 1.4, 1.834),
        (46.7003, 1.8, None),
        (-120.0, 2.8, 1.603),  # 30
        (-29.3134, d31, None),  # 31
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
