"""Camera lens, 9 elements, 85.01 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (62.349, 10.724, 1.618),  # 1
    (-608.043, 0.1, None),
    (46.634, 7.814, 1.8042),
    (131.372, 3.844, None),
    (1333.947, 2.5, 1.69895),  # 5
    (29.228, 1.033, None),
    (31.934, 8.971, 1.497),
    (379.949, 3.293, None),
    (-2627.945, 1.5, 1.6968),
    (35.241, 13.842, None),  # 10
    (0.0, 3.914, None),
    (-106.24, 1.5, 1.54814),
    (65.301, 6.444, None),
    (53.682, 5.186, 1.834),
    (-69.758, 9.302, None),  # 15
    (52.744, 4.5, 1.8042),
    (-145.715, 1.587, None),
    (-57.992, 1.3, 1.84666),
    (100.508, 18.613, None),
    (0.0, 2.8, 1.5168),  # 20
    (0.0, 0.517, None),  # 21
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
