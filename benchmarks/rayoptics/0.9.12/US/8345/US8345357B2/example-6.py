"""Projection lens, 15 elements, 42.4 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (110.415, 2.4, 1.62299),  # 1
    (37.258, 8.758, None),
    (-1641.382, 4.473, 1.7433),
    (-73.872, 7.966, None),
    (0.0, 2.477, 1.58913),  # 5
    (34.291, 11.282, None),
    (-29.398, 2.229, 1.62299),
    (-82.521, 2.166, None),
    (-993.445, 2.0, 1.62004),
    (55.505, 0.01, None),  # 10
    (55.505, 8.85, 1.6968),
    (-46.766, 1.025, None),
    (87.52, 4.618, 1.58913),
    (-160.176, 37.379, None),
    (0.0, 4.399, None),  # 15
    (-104.346, 1.8, 1.58913),
    (40.945, 5.185, None),
    (51.217, 6.044, 1.7552),
    (-3122.804, 6.41, None),
    (-191.868, 2.0, 1.6727),  # 20
    (57.653, 7.147, None),
    (70.038, 7.292, 1.497),
    (-70.038, 7.403, None),
    (72.603, 8.317, 1.45847),
    (-72.603, 3.021, None),  # 25
    (-85.577, 2.2, 1.8061),
    (57.083, 4.531, None),
    (115.818, 6.961, 1.497),
    (-68.794, 0.3, None),
    (60.065, 7.254, 1.497),  # 30
    (-173.902, 9.625, None),
    (0.0, 70.0, 1.5168),
    (0.0, 3.0, None),
    (0.0, 3.0, 1.50847),
    (0.0, 2.8463, None),  # 35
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
