"""Telephoto lens, 11 elements, 242.5 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (172.5356, 18.0, 1.60311),  # 1
    (-737.8629, 0.4901, None),
    (111.332, 16.3, 1.497),
    (562.81, 7.5, None),
    (-1884.602, 7.5, 1.6398),  # 5
    (96.627, 6.9993, None),
    (127.552, 12.2, 1.497),
    (1391.5963, 34.475, None),
    (-243.0338, 8.7, 1.734),
    (-125.9238, 7.0, 1.4645),  # 10
    (184.0246, 8.18, None),
    (1625.5754, 8.5, 1.68893),
    (-172.9688, 6.0, 1.49831),
    (75.1687, 44.0, None),
    (184.4792, 7.5, 1.7725),  # 15
    (-96.3731, 3.0002, None),
    (-89.2549, 3.0, 1.60342),
    (68.7166, 7.5, 1.6779),
    (-563.0149, 80.94783, None),  # 19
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
