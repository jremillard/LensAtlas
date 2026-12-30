"""Camera lens, 10 elements, 85.01 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (60.561, 10.986, 1.618),  # 1
    (-592.244, 0.1, None),
    (47.31, 7.463, 1.8042),
    (122.837, 2.314, None),
    (991.103, 4.142, 1.69895),  # 5
    (30.284, 0.988, None),
    (32.912, 8.768, 1.497),
    (238.182, 3.925, None),
    (-402.507, 4.086, 1.84666),
    (-58.134, 1.5, 1.744),  # 10
    (32.003, 14.065, None),
    (0.0, 8.783, None),
    (93.377, 1.5, 1.69895),
    (45.475, 6.079, 1.8042),
    (-64.139, 6.131, None),  # 15
    (32.411, 3.061, 1.7725),
    (49.321, 1.911, None),
    (-2041.322, 1.3, 1.72825),
    (48.072, 19.447, None),
    (0.0, 2.8, 1.5168),  # 20
    (0.0, 0.522, None),  # 21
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
