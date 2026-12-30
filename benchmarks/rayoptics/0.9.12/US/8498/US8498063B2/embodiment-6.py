"""Camera lens, 9 elements, 84.91 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (81.884, 9.139, 1.497),  # 1
    (-409.475, 0.1, None),
    (55.174, 8.08, 1.497),
    (237.497, 0.1, None),
    (42.538, 8.224, 1.8042),  # 5
    (124.196, 1.292, None),
    (249.198, 2.5, 1.74077),
    (32.635, 8.499, None),
    (-1077.765, 1.5, 1.6968),
    (43.949, 16.995, None),  # 10
    (0.0, 2.952, None),
    (2189.56, 1.5, 1.54814),
    (58.441, 5.58, None),
    (49.675, 5.148, 1.834),
    (-88.946, 9.889, None),  # 15
    (53.063, 4.5, 1.8042),
    (-140.138, 0.948, None),
    (-63.044, 1.3, 1.84666),
    (77.185, 19.225, None),
    (0.0, 2.8, 1.5168),  # 20
    (0.0, 0.525, None),  # 21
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
