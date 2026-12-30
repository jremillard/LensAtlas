"""Zoom lens, 11 elements, 30.53 to 141.21 mm, f/3.5 to 8.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d16, d22
    1: (31.64, 10.59, 8.173509),
    2: (9.25, 5.34, 39.681495),
    3: (2.02, 2.98, 81.491213),
}


def rows(d4, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-80.11, 1.5, 1.883),  # 1
        (29.54, 1.0, None),
        (30.97, 4.0, 1.75604),
        (257.0, d4, None),
        (3938.61, 2.73, 1.497),  # 5
        (-48.78, 0.16, None),
        (37.29, 3.21, 1.51742),
        (-43.14, 1.07, 1.84666),
        (-319.08, 0.16, None),
        (14.79, 3.78, 1.617),  # 10
        (58.58, 2.63, None),
        (0.0, 0.72, None),
        (-166.77, 1.98, 1.834),
        (14.41, 1.25, None),
        (26.49, 2.73, 1.62045),  # 15
        (-37.73, d16, None),
        (-52.47, 3.0, 1.5927),
        (-18.1, 2.44, None),
        (-17.55, 1.2, 1.72916),
        (-61.72, 5.26, None),  # 20
        (-15.45, 1.2, 1.48749),
        (-35.11, d22, None),  # 22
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
