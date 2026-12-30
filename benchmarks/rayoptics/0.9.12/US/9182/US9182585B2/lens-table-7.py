"""Endoscope objective, 9 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.6623, 1.883),  # 1
    (1.9404, 0.7629, None),
    (0.0, 0.0497, None),
    (0.0, 0.9935, 1.518),
    (0.0, 0.1714, None),  # 5
    (-5.68, 0.3893, 1.883),
    (3.4284, 0.3104, None),
    (94.611, 0.7739, 1.92286),
    (-3.7903, 0.6623, None),
    (-7.1402, 0.4967, 1.883),  # 10
    (-8.2872, 1.5233, None),
    (0.0, 0.0497, None),
    (-63.3015, 0.8867, 1.92286),
    (-2.8981, 0.4139, 2.0033),
    (8.3149, 0.0331, None),  # 15
    (0.0, 0.0497, None),
    (0.0, 0.7858, 1.48749),
    (-2.3952, 0.0828, None),
    (3.6431, 1.2605, 1.48749),
    (-1.889, 0.4967, 1.92286),  # 20
    (-2.9467, 0.7933, None),
    (0.0, 0.0497, None),
    (0.0, 0.0546, 1.53),
    (0.0, 5.9741, 1.72916),
    (0.0, 0.0166, 1.51),  # 25
    (0.0, 0.8279, 1.61062),
    (0.0, 0.3312, None),  # 27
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
