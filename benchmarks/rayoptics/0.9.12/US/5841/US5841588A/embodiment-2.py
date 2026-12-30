"""Zoom lens, 15 elements, 71.558 to 292 mm, f/4.04 to 5.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d13, d23, d27
    1: (3.08398, 3.58173, 50.67682, 22.89455, 40.201),
    2: (70.01885, 6.8652, 3.1613, 0.19173, 94.3233),
}


def rows(d5, d9, d13, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (218.5208, 2.2, 1.80384),  # 1
        (89.1647, 6.8, 1.49782),
        (-616.2205, 0.4, None),
        (94.7992, 5.8, 1.5168),
        (-1595.7825, d5, None),  # 5
        (-194.5494, 1.7, 1.79631),
        (45.8306, 2.5, None),
        (36.656, 4.6, 1.71736),
        (150.6743, d9, None),
        (-60.693, 1.5, 1.79631),  # 10
        (53.7211, 0.9, None),
        (69.4728, 4.4, 1.71736),
        (-100.0553, d13, None),
        (0.0, 1.5, None),
        (64.3911, 2.0, 1.80384),  # 15
        (36.2299, 4.0, 1.60311),
        (-138.374, 0.8, None),
        (982.0967, 5.5, 1.56384),
        (-72.2576, 1.5, 1.744),
        (-158.2483, 0.8, None),  # 20
        (73.7868, 4.5, 1.60311),
        (-39.8805, 1.5, 1.80384),
        (-140.2482, d23, None),
        (195.1388, 3.0, 1.69911),
        (-74.7013, 3.6, None),  # 25
        (-70.3422, 1.5, 1.772789),
        (32.5003, d27, None),  # 27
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
print(json.dumps(out))
