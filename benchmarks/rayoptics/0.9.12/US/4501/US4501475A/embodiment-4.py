"""Zoom lens, 18 elements, 35.16 to 104.93 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d22, d28, d30
    1: (2.0, 31.0, 9.76, 0.2, 35.99618),
    2: (16.5, 16.5, 5.5, 18.96, 35.99535),
    3: (30.0, 3.0, 5.9, 32.06, 35.99451),
}


def rows(d5, d12, d22, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (-364.082, 2.0, 1.80518),  # 1
        (204.616, 6.0, 1.6223),
        (-139.245, 0.2, None),
        (55.304, 4.0, 1.6968),
        (211.08, d5, None),  # 5
        (866.035, 1.2, 1.816),
        (20.213, 6.55, None),
        (-80.752, 2.8, 1.80518),
        (-41.601, 1.2, 1.816),
        (-631.263, 0.2, None),  # 10
        (34.746, 3.0, 1.80518),
        (76.396, d12, None),
        (39.771, 4.5, 1.62299),
        (-21.599, 1.0, 1.80518),
        (-49.836, 0.2, None),  # 15
        (29.467, 3.5, 1.6968),
        (-98.677, 1.79, None),
        (3426.221, 3.0, 1.80518),
        (-29.843, 1.2, 1.816),
        (71.973, 2.6, None),  # 20
        (-33.904, 1.0, 1.7859),
        (33.574, d22, None),
        (-61.746, 4.0, 1.713),
        (-28.572, 1.0, 1.80518),
        (-32.942, 0.2, None),  # 25
        (2488.937, 1.0, 1.834),
        (23.668, 6.8, 1.58913),
        (-59.078, d28, None),
        (43.954, 5.8, 1.56873),
        (160.04, d30, None),  # 30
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
