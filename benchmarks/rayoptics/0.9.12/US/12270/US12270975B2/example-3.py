"""Camera lens, 5 elements, 16 mm, f/10.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.02, None),  # 1
    (0.0, 1.1, 1.5168),
    (0.0, 0.5, None),
    (0.0, 0.02, None),
    (0.0, 1.1, 1.5168),  # 5
    (0.0, 0.5, None),
    (5.766, 2.948, 1.72916),
    (-10.279, 0.444, None),
    (-6.207, 0.7, 1.64769),
    (5.158, 4.036, None),  # 10
    (31.485, 1.906, 1.83481),
    (-12.249, 3.022, None),
    (-5.5, 0.6, 1.62004),
    (-64.086, 0.3, None),
    (-38.253, 1.591, 1.72916),  # 15
    (-7.424, 1.0, None),
    (0.0, 0.5, 1.5168),
    (0.0, 1.0, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.746, None),  # 20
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
