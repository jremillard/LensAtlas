"""Wide-angle lens, 8 elements, 4.54 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.23  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.957, 0.676, 1.497),  # 1
    (5.738, 0.125, None),
    (7.453, 0.22, 1.68),
    (4.658, 0.119, None),
    (6.529, 0.305, 1.535),  # 5
    (37.725, 0.346, None),
    (-57.373, 0.226, 1.65),
    (124.486, 0.309, None),
    (5.858, 0.272, 1.567),
    (4.151, 0.264, None),  # 10
    (6.121, 0.393, 1.544),
    (-4.457, 0.15, None),
    (-6.12, 0.22, 1.635),
    (-6.225, 0.845, None),
    (26.246, 0.28, 1.535),  # 15
    (1.652, 0.25, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.39, None),  # 18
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
