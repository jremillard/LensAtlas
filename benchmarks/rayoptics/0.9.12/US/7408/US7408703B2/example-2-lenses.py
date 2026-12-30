"""All-round camera, middle picture through lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.04  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-2.519, 0.6, 1.6727),  # 1
    (-17.248, 0.75, None),
    (25.568, 0.6, 1.72825),
    (2.451, 0.45, None),
    (16.328, 1.13, 1.5168),  # 5
    (-10.878, 5.1, None),
    (9.947, 3.02, 1.56883),
    (-8.364, 1.13, None),
    (0.0, 13.82, None),
    (0.0, 0.38, None),  # 10
    (-2.662, 2.87, 1.84665),
    (3.76, 1.52, 1.72916),
    (-4.125, 0.08, None),
    (5.822, 0.94, 1.72916),
    (737.67, 0.08, None),  # 15
    (3.017, 1.13, 1.72916),
    (6.441, 0.38, None),
    (0.0, 2.0, 1.5168),
    (0.0, 1.0488, None),  # 19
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
