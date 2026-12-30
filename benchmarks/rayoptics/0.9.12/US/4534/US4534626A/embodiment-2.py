"""Telephoto lens, 11 elements, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (59.8879, 8.6593, 1.4565),  # 1
    (-251.3768, 0.2021, None),
    (44.1635, 6.8041, 1.497),
    (233.0781, 3.0103, None),
    (-862.4809, 2.8866, 1.65412),  # 5
    (34.9286, 2.8866, None),
    (42.233, 5.6082, 1.618),
    (1869.8698, 13.454, None),
    (-78.7197, 3.5052, 1.734),
    (-41.0364, 2.0619, 1.4645),  # 10
    (57.4054, 5.287, None),
    (-396.6589, 3.299, 1.74077),
    (-45.4103, 1.6495, 1.50847),
    (26.7992, 17.882, None),
    (49.1045, 3.0923, 1.7725),  # 15
    (-46.2095, 1.2371, None),
    (-43.3235, 1.2371, 1.64769),
    (28.8379, 2.7629, 1.6779),
    (-317.9854, 1.6495, None),
    (0.0, 1.0309, 1.51633),  # 20
    (0.0, 30.99634, None),  # 21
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
out["f_b"] = None  # this program cannot calculate it
out["f_c"] = None  # this program cannot calculate it
print(json.dumps(out))
