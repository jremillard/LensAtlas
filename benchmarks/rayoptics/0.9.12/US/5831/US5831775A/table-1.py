"""Camera lens, 9 elements, 90 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (75.9, 3.7, 1.6935),  # 1
    (-4335.526, 6.4, None),
    (28.391, 4.9, 1.6968),
    (73.48, 0.85, None),
    (169.43, 1.7, 1.64831),  # 5
    (24.338, 21.98, None),
    (-25.585, 1.7, 1.62588),
    (-270.0, 6.2, 1.6935),
    (-34.992, 0.1, None),
    (195.639, 3.7, 1.6935),  # 10
    (-63.146, 0.9, None),
    (-78.903, 3.0, 1.80458),
    (-46.5, 10.9, None),
    (-34.0, 2.4, 1.80454),
    (117.0, 1.5, None),  # 15
    (91.0, 3.8, 1.76684),
    (-116.394, 36.943968, None),  # 17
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
