"""Projection lens, 7 elements, 31.8 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-3950.0, 4.5, 1.51742),  # 1
    (-48.797, 0.7, None),
    (22.6, 4.8, 1.717),
    (239.2, 1.54, None),
    (-94.369, 8.59, 1.57501),  # 5
    (9.241, 4.44, None),
    (0.0, 1.7, None),
    (-13.789, 8.69, 1.8044),
    (-18.268, 4.23, None),
    (23.198, 5.0, 1.497),  # 10
    (-37.5, 0.7, None),
    (39.889, 1.0, 1.71736),
    (14.616, 5.9, None),
    (25.759, 9.25, 1.59522),
    (-32.654, 1.41, None),  # 15
    (0.0, 20.0, 1.58913),
    (0.0, 6.0, None),
    (0.0, 1.1, 1.51823),
    (0.0, 3.95, None),
    (0.0, 0.0, None),  # 20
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
