"""Camera lens, 8 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (398.86, 12.02, 1.6935),  # 1
    (1750.85, 0.49, None),
    (100.36, 4.51, 1.4875),
    (47.43, 20.03, None),
    (139.81, 4.51, 1.5038),  # 5
    (47.9, 30.05, None),
    (173.69, 39.26, 1.762),
    (-481.58, 17.78, None),
    (785.15, 9.41, 1.7425),
    (-114.85, 5.5, None),  # 10
    (-308.31, 9.52, 1.8052),
    (127.72, 6.5, None),
    (-217.14, 8.01, 1.6),
    (-86.31, 13.0, None),
    (1003.75, 9.9, 1.6),  # 15
    (-129.4, 149.098541, None),  # 16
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
