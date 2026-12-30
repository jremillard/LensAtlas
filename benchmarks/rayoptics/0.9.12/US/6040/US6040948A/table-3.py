"""Zoom lens, 10 elements, 100 to 153.85 mm, f/4.63 to 7.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d13, d21
    1: (3.51, 16.98, 19.266123),
    2: (5.26, 2.03, 69.193974),
}


def rows(d10, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (46.2086, 3.74, 1.76715),  # 1
        (74.8365, 4.52, None),
        (-54.8957, 2.63, 1.80501),
        (356.2013, 6.82, None),
        (-315.7873, 4.03, 1.55371),  # 5
        (-90.1703, 0.18, None),
        (51.6415, 1.93, 1.805),
        (30.9629, 0.27, None),
        (33.958, 8.04, 1.57392),
        (-62.9161, d10, None),  # 10
        (0.0, 5.08, None),
        (175.2599, 9.35, 1.51408),
        (-433.2712, d13, None),
        (-104.9397, 9.36, 1.52586),
        (-34.8728, 5.16, None),  # 15
        (-34.0584, 4.34, 1.72489),
        (-176.5921, 9.04, None),
        (-37.069, 4.12, 1.76936),
        (-116.534, 0.26, None),
        (-145.8484, 5.94, 1.80501),  # 20
        (-92.0436, d21, None),  # 21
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
