"""Zoom lens, 14 elements, 100.05 to 400 mm, f/5.6 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d14, d25
    1: (3.33, 77.09, 46.897164),
    2: (28.98, 3.46, 94.864129),
}


def rows(d9, d14, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (91.0, 8.0, 1.48749),  # 1
        (251.125, 1.8, None),
        (109.005, 6.4, 1.497),
        (236.662, 1.8, None),
        (68.537, 4.0, 1.80518),  # 5
        (54.198, 20.25, None),
        (96.607, 9.8, 1.48749),
        (-161.961, 3.3, 1.69895),
        (-543.851, d9, None),
        (211.702, 1.8, 1.72916),  # 10
        (48.606, 6.4, None),
        (-53.796, 2.0, 1.6968),
        (51.158, 5.2, 1.84666),
        (513.925, d14, None),
        (72.961, 5.3, 1.55963),  # 15
        (-197.55, 0.1, None),
        (58.433, 7.0, 1.51633),
        (-85.532, 2.2, 1.80518),
        (532.841, 57.42, None),
        (62.071, 4.2, 1.56732),  # 20
        (-132.498, 2.96, None),
        (-42.229, 2.0, 1.7725),
        (47.953, 0.5, None),
        (42.779, 4.5, 1.61293),
        (4924.7, d25, None),  # 25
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
