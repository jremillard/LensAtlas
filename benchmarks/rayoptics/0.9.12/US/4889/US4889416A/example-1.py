"""Zoom lens, 11 elements, 20.32 to 30.536 mm, f/2.1 to 3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d21
    1: (18.598, 14.47977),
    2: (2.715, 20.86336),
}


def rows(d6, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (54.288, 1.5, 1.834),  # 1
        (17.468, 4.77, None),
        (20.742, 2.212, 1.84666),
        (45.455, 1.072, None),
        (-138.775, 2.3, 1.7725),  # 5
        (74.049, d6, None),
        (392.213, 1.5, 1.84666),
        (41.627, 2.809, 1.7725),
        (-61.018, 0.378, None),
        (33.924, 2.076, 1.834),  # 10
        (81.323, 0.2, None),
        (16.03, 5.92, 1.804),
        (88.193, 1.723, None),
        (448.73, 1.4, 1.84666),
        (15.006, 2.785, None),  # 15
        (24.956, 1.4, 1.7552),
        (12.276, 2.92, None),
        (19.344, 4.545, 1.8061),
        (-36.73, 0.66, None),
        (-18.714, 2.0, 1.62004),  # 20
        (-32.553, d21, None),  # 21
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
