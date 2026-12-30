"""Night vision lens, 10 elements, 161 mm, f/1.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (272.963, 10.16, 1.55671),  # 1
    (1030.086, 0.5, None),
    (210.803, 26.47, 1.55671),
    (-327.874, 5.72, 1.75693),
    (586.144, 0.5, None),  # 5
    (159.834, 22.61, 1.59181),
    (-432.323, 5.72, 1.52944),
    (174.625, 144.02, None),
    (53.009, 9.91, 1.55671),
    (-145.273, 3.56, 1.75693),  # 10
    (-412.784, 1.22, None),
    (0.0, 1.84, None),
    (0.0, 3.0, 1.54739),
    (0.0, 40.216, 1.69895),
    (0.0, 2.03, None),  # 15
    (-148.23, 3.05, 1.80518),
    (96.946, 5.525912, None),  # 17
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
