"""Camera lens, 9 elements, 35 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (25.641, 2.82, 1.8081),  # 1
    (42.407, 0.2, None),
    (17.806, 6.27, 1.497),
    (1633.777, 0.243, None),
    (119.959, 2.0, 1.6134),  # 5
    (11.434, 4.66, None),
    (0.0, 4.78, None),
    (-13.365, 1.5, 1.8548),
    (58.53, 6.0, 1.497),
    (-17.008, 1.329, None),  # 10
    (61.353, 5.2, 1.9053),
    (-36.177, 1.797, None),
    (19.74, 8.35, 1.497),
    (-16.759, 2.0, 1.5174),
    (14.063, 3.396, None),  # 15
    (47.525, 5.88, 1.762),
    (-195.809, 15.164, None),  # 17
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
