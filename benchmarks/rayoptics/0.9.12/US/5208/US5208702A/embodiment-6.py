"""Endoscope objective, 5 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2843, 1.883),  # 1
    (0.6347, 0.7392, None),
    (7.1449, 0.7168, 1.883),
    (-1.3822, 0.0758, None),
    (0.0, 0.4972, None),  # 5
    (0.0, 0.9476, 1.52),
    (0.0, 0.1315, None),
    (7.014, 0.8552, 1.60729),
    (-0.9595, 0.2211, 1.84666),
    (-2.2867, 0.7169, None),  # 10
    (3.2304, 0.5054, 1.72916),
    (0.0, 0.9476, 1.54814),
    (0.0, 0.2527, 1.52287),
    (0.0, -0.080901, None),  # 14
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
