"""Camera lens, 5 elements, 5.7 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.28  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-38.091, 0.7, 1.57125),  # 1
    (3.504, 0.95, None),
    (-31.367, 2.01, 1.83932),
    (-5.841, 4.01, None),
    (23.2, 2.49, 1.71615),  # 5
    (-6.898, 0.12, None),
    (37.294, 0.7, 1.85503),
    (5.215, 0.35, None),
    (9.966, 2.54, 1.71615),
    (-9.966, 3.84, None),  # 10
    (0.0, 4.15, 1.51872),
    (0.0, -0.00681, None),  # 12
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
