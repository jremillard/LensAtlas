"""Zoom lens, 13 elements, 50 to 135 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d11, d13, d24
    1: (1e10, 1.708, 32.697, 9.198, 40.073),
    2: (1e10, 37.706, 3.338, 2.559, 40.073),
    3: (421.243, 6.488, 35.699, 10.997, 40.073),
}


def rows(d5, d11, d13, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (119.7, 1.75, 1.80518),  # 1
        (55.25, 8.0, 1.6779),
        (290.506, 0.1, None),
        (71.202, 5.2, 1.66672),
        (480.487, d5, None),  # 5
        (-679.158, 1.3, 1.6968),
        (22.576, 4.55, None),
        (-260.766, 1.2, 1.6583),
        (72.886, 0.5, None),
        (32.797, 3.2, 1.80518),  # 10
        (102.552, d11, None),
        (-49.062, 1.2, 1.67025),
        (-140.757, d13, None),
        (520.3, 3.2, 1.6223),
        (-47.86, 0.1, None),  # 15
        (37.413, 6.0, 1.51454),
        (765.579, 0.1, None),
        (24.293, 5.5, 1.51823),
        (-248.661, 2.0, 1.79504),
        (28.696, 35.0, None),  # 20
        (-17.69, 2.0, 1.67003),
        (-24.516, 0.1, None),
        (248.76, 4.5, 1.6228),
        (-58.913, d24, None),  # 24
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
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
