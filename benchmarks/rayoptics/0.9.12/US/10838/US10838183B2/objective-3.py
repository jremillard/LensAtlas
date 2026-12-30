"""Microscope objective 40x NA 0.93, 13 elements, 4.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 0.22  # no value depends on it

POSITIONS = {  # d15, d18, d22, d23
    1: (0.867, 0.94, 0.47, 0.17),
    2: (0.341, 1.466, 0.496, 0.11),
    3: (1.466, 0.341, 0.445, 0.23),
}


def rows(d15, d18, d22, d23):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (6.6782, 2.351, 1.74341),  # 1
        (12.2198, 1.985, None),
        (28.3272, 1.129, 1.75844),
        (4.8862, 2.985, None),
        (-5.6909, 1.0, 1.64132),  # 5
        (9.8031, 5.38, 1.57098),
        (-10.0874, 3.648, None),
        (18.1577, 5.301, 1.43985),
        (-8.4461, 1.55, 1.74435),
        (-27.0695, 0.196, None),  # 10
        (39.0636, 2.402, 1.43985),
        (-34.1927, 0.196, None),
        (9.6242, 6.133, 1.43985),
        (-17.2319, 1.5, 1.64132),
        (1734.7605, d15, None),  # 15
        (20.4682, 3.01, 1.43985),
        (-12.9772, 1.2, 1.64132),
        (698.7307, d18, None),
        (10.6072, 1.991, 1.43985),
        (23.066, 0.2, None),  # 20
        (2.7056, 3.049, 1.77621),
        (2.5241, d22, None),
        (0.0, d23, 1.52626),
        (0.0, 0.0, None),  # 24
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["bf_3"] = focus(lens)
print(json.dumps(out))
