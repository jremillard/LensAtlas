"""Slender rigid endoscope with few lenses, objective and relays, field 60 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.41  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.8, 1.8061),  # 1
    (5.1239, 80.2734, None),
    (46.7013, 1.5, 1.51633),
    (0.0, 1.5, 1.51633),
    (-46.7013, 85.1824, None),  # 5
    (45.0033, 3.0, 1.51633),
    (-45.0033, 7.0, None),
    (0.0, 77.6197, None),
    (68.6864, 3.0, 1.58913),
    (-11.2095, 1.0, 1.76182),  # 10
    (-23.7341, 79.1246, None),
    (0.0, 20.1878, None),
    (21.8541, 3.0, 1.51633),
    (-21.8541, 19.202, None),
    (0.0, 1.0, 1.51633),  # 15
    (0.0, 3.1818, None),
    (13.71, 1.37, 1.72),
    (-13.71, 1.0, 1.78472),
    (0.0, 6.6282, None),
    (-6.812, 1.5, 1.84666),  # 20
    (-3.705, 0.8, 1.62374),
    (8.719, 4.526, None),
    (18.929, 2.76, 1.62041),
    (-13.442, 0.2, None),
    (9.197, 4.71, 1.51633),  # 25
    (-9.197, 0.8, 1.85026),
    (23.081, 3.596, None),
    (0.0, 1.0, 1.51633),
    (0.0, 14.1, None),
    (0.0, 0.0, None),  # 30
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
out["image_distance_1"] = None  # this program cannot calculate it
out["image_distance_2"] = None  # this program cannot calculate it
out["image_distance_3"] = None  # this program cannot calculate it
print(json.dumps(out))
