"""Endoscope objective, 10 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it
DISTANCE = 0.133724  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 2.006, 1.51633),  # 1
    (0.0, 0.9168, None),
    (-3.4978, 0.6996, 1.72916),
    (-2.3121, 0.1337, None),
    (7.486, 1.1114, 1.497),  # 5
    (-4.8326, 0.403, None),
    (5.9694, 1.4327, 1.43389),
    (-3.2278, 0.4307, 1.64769),
    (-5.5916, 0.4042, None),
    (3.934, 1.2198, 1.497),  # 10
    (-5.3503, 0.4952, 1.74077),
    (9.0002, 1.1745, None),
    (-4.3317, 0.1855, 1.71736),
    (1.7362, 0.7429, 1.497),
    (14.1672, 0.1337, None),  # 15
    (2.0963, 1.1649, 1.7618),
    (-1.7501, 0.7362, 1.6935),
    (1.2259, 38.5559, None),  # 18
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
print(json.dumps(out))
