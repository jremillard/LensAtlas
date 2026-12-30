"""Camera lens, 7 elements, 16 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (20.328, 2.58, 1.7432),  # 1
    (212.1, 0.3, None),
    (10.726, 2.62, 1.54814),
    (6.15, 2.0, None),
    (0.0, 3.05, None),  # 5
    (0.0, 2.77, None),
    (-6.813, 2.63, 1.74077),
    (-1775.627, 3.5, 1.7725),
    (-10.583, 0.3, None),
    (77.633, 3.45, 1.7725),  # 10
    (-22.816, 0.3, None),
    (20.494, 2.25, 1.84666),
    (11.304, 1.27, None),
    (13.022, 3.53, 1.7432),
    (200.52, 9.74, None),  # 15
    (0.0, 0.75, 1.51633),
    (0.0, 0.501217, None),  # 17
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
