"""Camera lens, 6 elements, 10 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.5  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (3.0426, 0.8187, 1.7725),  # 1
    (7.1238, 0.2632, None),
    (-26.4685, 0.2924, 1.72825),
    (3.9081, 0.731, 1.48749),
    (27.2801, 0.3801, None),  # 5
    (0.0, 0.2865, None),
    (28.2087, 0.2632, 1.47069),
    (2.7853, 0.9211, 1.6393),
    (-9.8326, 1.227, None),
    (-2.0517, 0.2924, 1.883),  # 10
    (-3.2353, 4.407557, None),  # 11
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
