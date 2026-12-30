"""Wide-angle zoom lens for projection television, wide-angle end, 11 elements, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.597, 0.229, 1.697),  # 1
    (7.125, 0.01, None),
    (1.347, 0.09, 1.62041),
    (0.595, 0.249, None),
    (-2.995, 0.057, 1.48749),  # 5
    (0.66, 0.164, None),
    (0.701, 0.096, 1.84666),
    (0.919, 0.583, None),
    (1.345, 0.083, 1.834),
    (-105.733, 0.489, None),  # 10
    (20.646, 0.181, 1.6968),
    (-0.446, 0.09, 1.84666),
    (-1.24, 0.07, None),
    (-1.774, 0.054, 1.68893),
    (5.045, 0.179, None),  # 15
    (-22.239, 0.067, 1.80518),
    (2.056, 0.141, None),
    (32.734, 0.136, 1.72916),
    (-1.764, 0.004, None),
    (2.316, 0.219, 1.7847),  # 20
    (-2.476, 0.157, None),
    (0.0, 1.032, 1.51633),
    (0.0, 0.4193576, None),  # 23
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
