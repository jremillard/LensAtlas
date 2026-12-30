"""Camera lens, 8 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (431.34, 12.02, 1.6968),  # 1
    (1865.48, 0.49, None),
    (103.89, 4.51, 1.4875),
    (48.92, 20.03, None),
    (147.38, 4.51, 1.5038),  # 5
    (48.28, 30.05, None),
    (158.12, 39.26, 1.7495),
    (-309.2, 17.78, None),
    (557.59, 9.41, 1.7425),
    (-109.17, 1.996, None),  # 10
    (-156.56, 9.52, 1.8052),
    (131.46, 10.004, None),
    (-222.17, 8.01, 1.6),
    (-77.0, 12.99, None),
    (622.16, 9.9, 1.6031),  # 15
    (-155.61, 149.318709, None),  # 16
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
