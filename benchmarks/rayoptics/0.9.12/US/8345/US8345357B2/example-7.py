"""Projection lens, 15 elements, 42.4 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (118.829, 2.4, 1.62299),  # 1
    (37.042, 8.244, None),
    (593.025, 4.894, 1.7433),
    (-76.656, 7.627, None),
    (0.0, 2.792, 1.58913),  # 5
    (33.014, 11.285, None),
    (-28.745, 2.8, 1.62299),
    (-91.622, 1.896, None),
    (-766.965, 2.0, 1.62004),
    (54.506, 0.01, None),  # 10
    (54.506, 9.187, 1.6968),
    (-44.154, 1.0, None),
    (84.903, 4.451, 1.58913),
    (-201.43, 40.443, None),
    (0.0, 4.051, None),  # 15
    (-94.139, 1.8, 1.58913),
    (42.959, 4.838, None),
    (52.565, 4.131, 1.7552),
    (-1135.575, 6.53, None),
    (-162.677, 2.0, 1.6727),  # 20
    (54.801, 4.528, None),
    (61.693, 8.132, 1.45847),
    (-61.693, 7.452, None),
    (67.072, 8.602, 1.45847),
    (-67.072, 3.107, None),  # 25
    (-75.577, 2.2, 1.8061),
    (57.49, 4.209, None),
    (100.835, 7.635, 1.497),
    (-62.605, 0.394, None),
    (59.356, 7.038, 1.497),  # 30
    (-212.198, 9.845, None),
    (0.0, 70.0, 1.5168),
    (0.0, 3.0, None),
    (0.0, 3.0, 1.50847),
    (0.0, 2.8521, None),  # 35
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
