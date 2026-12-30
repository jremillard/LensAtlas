"""Camera lens, 18 elements, 35.8 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (55.908, 1.2, 1.84666),  # 1
    (35.502, 6.5, 1.497),
    (19520.916, 0.1, None),
    (33.441, 5.8, 1.497),
    (605.665, 1.0, None),  # 5
    (390.909, 2.75, 1.84666),
    (-33.753, 0.9, 1.73947),
    (78.878, 1.721, None),
    (107.012, 0.9, 1.82875),
    (15.47, 1.989, 1.94595),  # 10
    (24.369, 3.574, None),
    (-24.139, 0.9, 1.90265),
    (134.545, 12.369, None),
    (81.729, 3.047, 1.7725),
    (-28.356, 3.257, None),  # 15
    (-21.0, 0.9, 1.84666),
    (-33.468, 9.047, None),
    (0.0, 1.0, None),
    (21.902, 3.583, 1.71575),
    (-56.302, 0.1, None),  # 20
    (32.37, 3.067, 1.497),
    (-23.633, 0.9, 1.84666),
    (59.851, 3.347, None),
    (-62.004, 2.621, 1.84666),
    (-14.192, 0.9, 1.72342),  # 25
    (23.901, 1.952, None),
    (36.585, 2.382, 1.73753),
    (-51.229, 8.521, None),
    (-13.522, 0.95, 1.90265),
    (-32.683, 3.5254, None),  # 30
    (30.872, 2.996, 1.7115),
    (-410.456, 11.0, None),
    (0.0, 4.2, 1.5168),
    (0.0, 1.0, None),  # 34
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
