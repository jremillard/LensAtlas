"""Copying lens, 8 elements, 1 mm, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.17723, 0.03477, 1.63854),  # 1
    (0.26685, 0.00436, None),
    (0.16002, 0.02045, 1.68893),
    (0.12269, 0.04681, None),
    (1.15057, 0.01477, 1.51633),  # 5
    (22.72233, 0.01136, None),
    (0.0, 0.01102, 1.71736),
    (2.13903, 0.02806, None),
    (0.0, 0.02806, None),
    (-2.13903, 0.01102, 1.71736),  # 10
    (0.0, 0.01136, None),
    (-22.72233, 0.01477, 1.51633),
    (-1.15057, 0.04681, None),
    (-0.12269, 0.02045, 1.68893),
    (-0.16002, 0.00436, None),  # 15
    (-0.26685, 0.03477, 1.63854),
    (-0.17723, 0.8037313, None),  # 17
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
