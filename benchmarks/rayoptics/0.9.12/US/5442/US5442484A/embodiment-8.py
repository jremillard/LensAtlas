"""Projection television lens with gap for a mirror, 24 mm F/4.5, embodiment 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (135.58642, 12.0, 1.6998),  # 1
    (874.87953, 0.09, None),
    (126.33461, 2.84, 1.61686),
    (30.51499, 10.38, None),
    (98.05461, 2.84, 1.64129),  # 5
    (30.15873, 45.13, None),
    (723.13709, 27.18, 1.81264),
    (-63.30892, 0.0, None),
    (0.0, 41.97, None),
    (-109.36421, 3.03, 1.81264),  # 10
    (40.89621, 18.0, 1.73234),
    (-66.03057, 0.1, None),
    (569.43909, 6.07, 1.6998),
    (-131.03458, 0.1, None),
    (124.74636, 7.64, 1.6998),  # 15
    (0.0, 5.0, None),
    (0.0, 51.0, 1.51872),
    (0.0, 10.91915, None),  # 18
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
