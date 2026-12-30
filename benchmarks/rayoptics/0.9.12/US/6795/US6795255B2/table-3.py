"""Cinema projection lens, 60 mm, F/1.9, seven single lenses, for a flat film. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (58.672, 6.436, 1.68893),  # 1
    (-69.023, 0.8, None),
    (-52.519, 2.892, 1.71736),
    (-2339.829, 0.2, None),
    (25.774, 7.955, 1.64),  # 5
    (-140.168, 0.2, None),
    (738.395, 4.0, 1.6727),
    (18.251, 12.868, None),
    (-16.267, 3.0, 1.71736),
    (112.132, 1.3, None),  # 10
    (-188.336, 5.849, 1.7),
    (-24.858, 0.1, None),
    (70.379, 8.858, 1.7),
    (-40.309, 36.617, None),  # 14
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
