"""Camera lens, 11 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (217.54, 16.0, 1.5168),  # 1
    (871.54, 0.41, None),
    (122.0, 9.83, 1.6204),
    (54.4, 24.0, None),
    (125.98, 8.57, 1.6204),  # 5
    (55.51, 16.88, None),
    (327.89, 49.12, 1.7618),
    (-355.46, 10.0, None),
    (597.62, 9.22, 1.8052),
    (1232.92, 8.0, None),  # 10
    (274.02, 20.15, 1.805),
    (-113.99, 1.02, None),
    (-190.47, 7.72, 1.8052),
    (130.2, 12.0, None),
    (-173.74, 8.6, 1.6968),  # 15
    (-106.87, 0.41, None),
    (-190.96, 5.0, 1.8052),
    (-2780.97, 14.5, 1.7425),
    (-126.31, 12.0, None),
    (487.45, 17.5, 1.6968),  # 20
    (-234.07, 151.084942, None),  # 21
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
