"""Projection lens, 15 elements, 42.4 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (110.289, 2.4, 1.62299),  # 1
    (37.759, 8.293, None),
    (-3413.137, 4.516, 1.7433),
    (-71.883, 5.349, None),
    (0.0, 1.8, 1.58913),  # 5
    (37.628, 12.536, None),
    (-29.925, 2.8, 1.62299),
    (-83.33, 3.271, None),
    (-318.438, 3.308, 1.62004),
    (67.978, 0.01, None),  # 10
    (67.978, 8.027, 1.6968),
    (-48.533, 1.0, None),
    (82.672, 4.443, 1.58913),
    (-217.875, 39.605, None),
    (0.0, 5.923, None),  # 15
    (-94.694, 1.8, 1.58913),
    (41.394, 4.47, None),
    (50.378, 4.455, 1.7552),
    (-1548.447, 4.512, None),
    (-214.785, 2.0, 1.6727),  # 20
    (56.061, 6.462, None),
    (68.281, 7.451, 1.45847),
    (-68.281, 7.461, None),
    (69.343, 9.761, 1.497),
    (-69.343, 3.089, None),  # 25
    (-78.977, 2.2, 1.8061),
    (57.228, 4.5, None),
    (114.685, 7.055, 1.497),
    (-67.444, 0.419, None),
    (61.878, 7.107, 1.497),  # 30
    (-172.483, 9.5, None),
    (0.0, 70.0, 1.5168),
    (0.0, 3.0, None),
    (0.0, 3.0, 1.50847),
    (0.0, 2.8503, None),  # 35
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
