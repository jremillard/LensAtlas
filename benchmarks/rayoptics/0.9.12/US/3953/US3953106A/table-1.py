"""Camera lens, 13 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-0.5729, 0.0121, 1.6935),  # 1
    (0.5165, 0.0243, 1.72151),
    (1.9879, 0.0126, None),
    (-1.5181, 0.0121, 1.6935),
    (1.8216, 0.0134, None),  # 5
    (1.0557, 0.0267, 1.80518),
    (3.6837, 0.1245, None),
    (-2.1033, 0.0389, 1.48749),
    (-0.4572, 0.0202, None),
    (1.2422, 0.0146, 1.72151),  # 10
    (0.4126, 0.0144, None),
    (0.4373, 0.0462, 1.6935),
    (0.0, 0.0292, None),
    (0.3011, 0.0512, 1.48749),
    (-5.2238, 0.0025, None),  # 15
    (0.2964, 0.0379, 1.48749),
    (1.04, 0.0406, None),
    (-5.5206, 0.0162, 1.7859),
    (0.195, 0.0358, 1.47069),
    (0.559, 0.4193, None),  # 20
    (-0.1668, 0.0115, 1.713),
    (-1.1098, 0.0271, None),
    (3.897, 0.0427, 1.5927),
    (-0.2639, 0.353467, None),  # 24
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
