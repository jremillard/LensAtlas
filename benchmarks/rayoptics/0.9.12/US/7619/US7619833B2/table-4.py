"""Projection lens, 15 elements, 15.93 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (57.024, 2.83, 1.834),  # 1
    (255.876, 1.03, None),
    (43.945, 1.2, 1.834),
    (11.828, 4.86, None),
    (1123.533, 1.2, 1.8042),  # 5
    (22.145, 3.57, None),
    (-30.726, 1.53, 1.834),
    (91.987, 5.93, 1.6727),
    (-24.554, 0.2, None),
    (491.147, 4.61, 1.8042),  # 10
    (-42.678, 6.13, None),
    (-21.826, 3.16, 1.497),
    (-18.064, 27.91, None),
    (-109.522, 3.33, 1.497),
    (-23.604, 0.2, None),  # 15
    (-109.738, 2.18, 1.8061),
    (-41.717, 2.38, None),
    (-18.823, 1.0, 1.834),
    (20.298, 5.57, 1.6727),
    (-67.695, 0.2, None),  # 20
    (43.965, 6.47, 1.497),
    (-23.153, 0.2, None),
    (41.966, 1.2, 1.834),
    (16.723, 7.39, 1.48749),
    (-151.455, 34.0, None),  # 25
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (0.0, 3.0, 1.48745),
    (0.0, 0.6203419, None),  # 29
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
