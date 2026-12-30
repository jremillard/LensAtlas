"""Zoom projection lens, 14 elements, 106 to 214 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 10000.0  # of the object

POSITIONS = {  # d5, d10, d12
    1: (3.43, 40.92, 3.3),
    2: (42.94, 2.78, 1.93),
}


def rows(d5, d10, d12):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (202.604, 4.0, 1.80518),  # 1
        (114.6, 12.5, 1.5168),
        (-1845.349, 0.2, None),
        (101.182, 11.0, 1.5168),
        (1191.436, d5, None),  # 5
        (358.778, 3.0, 1.7725),
        (59.052, 30.0, None),
        (-76.082, 3.0, 1.5891),
        (83.466, 7.0, 1.80518),
        (-16832.776, d10, None),  # 10
        (-139.625, 2.0, 1.5168),
        (466.177, d12, None),
        (215.18, 5.0, 1.6477),
        (-110.333, 0.2, None),
        (40.69, 7.0, 1.5407),  # 15
        (-290.06, 3.2, 1.8061),
        (44.492, 122.3, None),
        (-1191.86, 14.0, 1.497),
        (-130.847, 0.2, None),
        (555.052, 16.0, 1.497),  # 20
        (-177.528, 0.3, None),
        (197.911, 20.0, 1.497),
        (-197.898, 4.0, 1.7569),
        (554.833, 20.9, None),
        (0.0, 110.0, 1.5168),  # 25
        (0.0, 185.0, 1.5152),
        (0.0, 23.816, None),  # 27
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
lens = build(table, distance=DISTANCE)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_2"] = focus(lens)
print(json.dumps(out))
