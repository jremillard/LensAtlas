"""Camera lens, 12 elements, 235 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (123.961, 12.8, 1.4952),  # 1
    (-293.44, 0.3, None),
    (82.779, 11.6, 1.4952),
    (-12010.57, 2.0, None),
    (-758.841, 3.0, 1.6815),  # 5
    (114.098, 62.4, None),
    (-115.653, 2.0, 1.65446),
    (-162.407, 1.1, None),
    (78.744, 3.2, 1.60311),
    (224.305, 2.4, None),  # 10
    (-61349.691, 5.2, 1.71736),
    (-55.995, 1.5, 1.60311),
    (212.138, 2.5, None),
    (-146.785, 1.4, 1.67),
    (57.112, 2.0, None),  # 15
    (42.232, 1.5, 1.5834),
    (51.98, 2.0, None),
    (60.556, 2.0, 1.5834),
    (44.969, 15.399, None),
    (0.0, 1.2, None),  # 20
    (293.167, 5.6, 1.60311),
    (-33.317, 1.3, 1.65446),
    (-65.959, 24.6, None),
    (0.0, 1.5, 1.5168),
    (0.0, 57.382982, None),  # 25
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
