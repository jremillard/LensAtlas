"""Endoscope objective, 7 elements, 1 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1839, 1.883),  # 1
    (0.7822, 1.1873, None),
    (11.7683, 0.3704, 1.7859),
    (1.275, 0.9194, 1.64769),
    (-1.611, 0.0, None),  # 5
    (0.0, 0.2443, None),
    (0.0, 0.1313, 1.51633),
    (0.0, 0.3152, None),
    (4.0305, 0.3677, 1.53256),
    (-0.943, 0.1313, 1.84666),  # 10
    (-1.5808, 0.0263, None),
    (1.8529, 0.415, 1.72916),
    (-1.8529, 0.1313, 1.72825),
    (1.2774, 0.3888, None),
    (0.0, 0.6751, 1.54869),  # 15
    (0.0, 0.394, 1.51633),
    (0.0, 2.0273, 1.695),
    (0.0, 0.0005, None),
    (0.0, 0.2842, 1.695),
    (0.0, 0.0004, None),  # 20
    (0.0, 0.1313, 1.51633),
    (0.0, -0.177323, None),  # 22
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
