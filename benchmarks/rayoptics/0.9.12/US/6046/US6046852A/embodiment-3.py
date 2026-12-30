"""Camera lens, 12 elements, 236 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (118.597, 12.8, 1.4952),  # 1
    (-317.987, 0.336, None),
    (91.844, 11.6, 1.4952),
    (-637.093, 2.016, None),
    (-391.734, 2.96, 1.6815),  # 5
    (132.684, 62.4, None),
    (-104.212, 2.0, 1.65446),
    (-163.145, 1.08, None),
    (85.118, 3.2, 1.60311),
    (474.044, 2.4, None),  # 10
    (-1363.419, 5.2, 1.71736),
    (-53.358, 1.48, 1.60311),
    (338.866, 2.52, None),
    (-173.4, 1.36, 1.67),
    (52.435, 2.0, None),  # 15
    (40.163, 1.5, 1.5834),
    (50.774, 2.0, None),
    (70.431, 2.0, 1.5834),
    (47.223, 9.0, None),
    (0.0, 1.2, None),  # 20
    (521.11, 5.6, 1.60311),
    (-33.634, 1.28, 1.65446),
    (-63.807, 24.64, None),
    (0.0, 1.44, 1.5168),
    (0.0, 57.378136, None),  # 25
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
