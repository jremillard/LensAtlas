"""Camera lens, 7 elements, 1 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.87785, 0.11823, 1.7725),  # 1
    (6.16969, 0.00291, None),
    (0.55216, 0.10121, 1.713),
    (0.89993, 0.03729, None),
    (1.69652, 0.04458, 1.62004),  # 5
    (0.34887, 0.34306, None),
    (-0.34887, 0.02907, 1.78472),
    (138.385, 0.14027, 1.7725),
    (-0.55565, 0.00291, None),
    (-2.74235, 0.10079, 1.883),  # 10
    (-0.68806, 0.00291, None),
    (1.80447, 0.06202, 1.713),
    (-7.56398, 0.70782, None),  # 13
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
