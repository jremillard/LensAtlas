"""Zoom projection lens, 8 elements, 117 to 175.5 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d17
    1: (3721.1, 43.04, 190.1465),
    2: (3720.7, 18.29, 219.1015),
    3: (3720.4, 1.8, 248.5435),
}


def rows(d6, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (102.44523, 3.8, 1.834),  # 1
        (48.76589, 15.5, None),
        (-386.84997, 3.8, 1.712999),
        (111.07785, 3.59, None),
        (79.1798, 8.0, 1.728251),  # 5
        (914.40918, d6, None),
        (0.0, 6.0, 1.712999),
        (-150.26591, 0.3, None),
        (82.5005, 5.0, 1.516798),
        (320.65297, 24.27, None),  # 10
        (0.0, 5.49, None),
        (-55.15337, 5.5, 1.717359),
        (259.9815, 7.41, None),
        (-146.49466, 5.0, 1.712999),
        (-63.88569, 0.3, None),  # 15
        (-977.80369, 8.0, 1.563839),
        (-65.8604, d17, None),  # 17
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
