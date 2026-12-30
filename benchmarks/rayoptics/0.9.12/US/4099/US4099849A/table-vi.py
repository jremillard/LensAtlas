"""Camera lens, 9 elements, 35 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (31.195, 2.998, 1.517),  # 1
    (20.569, 7.074, None),
    (-96.642, 2.829, 1.785),
    (-58.277, 0.726, None),
    (18.356, 4.321, 1.723),  # 5
    (12.649, 11.925, None),
    (53.996, 2.8, 1.831),
    (-172.838, 3.0, None),
    (-22.95, 2.695, 1.741),
    (-276.177, 0.72, None),  # 10
    (-76.849, 6.081, 1.757),
    (-19.8, 2.0, None),
    (51.599, 3.0, 1.847),
    (31.353, 2.332, None),
    (82.914, 7.0, 1.8),  # 15
    (-25.647, 3.0, 1.805),
    (-57.034, 39.5947, None),  # 17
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
