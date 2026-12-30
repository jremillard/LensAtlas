"""Projection lens, 13 elements, 15.93 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (26.021, 1.2, 1.84666),  # 1
    (14.422, 5.57, None),
    (4012.887, 3.35, 1.8061),
    (-44.639, 0.2, None),
    (-219.663, 1.2, 1.72916),  # 5
    (17.344, 2.65, None),
    (259.273, 2.1, 1.84666),
    (34.823, 6.41, None),
    (360.892, 4.77, 1.62004),
    (-33.216, 2.66, None),  # 10
    (-17.354, 5.18, 1.497),
    (-16.494, 3.46, None),
    (57.11, 4.0, 1.72825),
    (-135.771, 20.68, None),
    (-35.818, 1.2, 1.8042),  # 15
    (19.199, 4.96, 1.48749),
    (-31.024, 7.97, None),
    (45.447, 5.92, 1.497),
    (-26.734, 0.2, None),
    (43.045, 1.2, 1.8061),  # 20
    (16.228, 7.01, 1.48749),
    (-124.966, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (0.0, 3.0, 1.48745),  # 25
    (0.0, 0.6429844, None),  # 26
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
