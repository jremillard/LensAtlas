"""Zoom photo system for a microscope, 45 to 900 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d14, d20
    1: (57.957, 28.819, 2.419, 3.797),
    2: (38.572, 5.002, 26.379, 23.04),
    3: (11.012, 40.222, 3.678, 38.079),
}


def rows(d8, d11, d14, d20):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (0.0, 171.0, None),  # 1
        (83.7637, 4.2251, 1.48749),
        (-122.3144, 0.11, None),
        (119.605, 4.8276, 1.497),
        (-66.7389, 2.0, 1.834),  # 5
        (-872.6535, 54.2925, None),
        (290.0087, 4.5274, 1.48749),
        (-89.6797, d8, None),
        (36.2112, 0.8953, 1.72916),
        (10.115, 1.4238, 1.76182),  # 10
        (14.5283, d11, None),
        (21.4153, 2.3322, 1.7495),
        (11.7863, 2.9693, 1.48749),
        (-23.1627, d14, None),
        (0.0, 1.5, None),  # 15
        (-104.5021, 1.872, 1.6779),
        (-27.2425, 0.1, None),
        (17.9714, 2.0, 1.76182),
        (10.8489, 3.0, 1.497),
        (-79.1553, d20, None),  # 20
        (489.6959, 1.1989, 1.755),
        (11.0202, 1.8964, None),
        (-5.1555, 4.359, 1.755),
        (28.5111, 5.1668, 1.48749),
        (-7.7846, 0.1, None),  # 25
        (-10400.0, 2.1066, 1.755),
        (-22.2202, 41.1071, None),  # 27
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
