"""Camera lens, 10 elements, 18.6 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.93  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-64.53, 0.75, 1.57),  # 1
    (16.82, 8.43, None),
    (-17.03, 7.42, 1.88),
    (-22.5, 0.1, None),
    (39.73, 3.19, 2.0),  # 5
    (-169.81, 14.72, None),
    (0.0, 0.0, None),
    (70.55, 2.93, 1.57),
    (-33.6, 0.49, 1.85),
    (18.6, 4.45, 1.5),  # 10
    (-30.36, 0.15, None),
    (23.8, 5.03, 1.74),
    (33.02, 18.76, None),
    (41.1, 2.73, 2.0),
    (-118.59, 0.1, None),  # 15
    (23.28, 4.62, 1.5),
    (-62.49, 0.72, 1.73),
    (21.53, 2.0, None),
    (0.0, 0.5, 1.52),
    (0.0, 6.91, None),  # 20
    (0.0, 0.7, 1.52),
    (0.0, 0.4, None),  # 22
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
