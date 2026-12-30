"""Wide-angle lens, 8 elements, 4.32 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.22  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.97, 0.748, 1.497),  # 1
    (6.51, 0.1, None),
    (7.685, 0.21, 1.755),
    (5.137, 0.22, None),
    (33.136, 0.21, 1.517),  # 5
    (31.079, 0.1, None),
    (7.665, 0.304, 1.744),
    (15.263, 0.399, None),
    (7.033, 0.238, 1.567),
    (4.547, 0.253, None),  # 10
    (6.013, 0.491, 1.544),
    (-3.869, 0.157, None),
    (-7.049, 0.21, 1.635),
    (-14.417, 0.945, None),
    (50.007, 0.38, 1.535),  # 15
    (1.78, 0.25, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.175, None),  # 18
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
