"""Microscope objective with a liquid lens for focusing, 45x/0.50. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.18  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 18.98786, None),  # 1
    (8.6135, 2.8, 1.54739),
    (-4.8225, 2.2, 1.55232),
    (3.125, 0.75, None),
    (0.0, 0.1, None),  # 5
    (0.0, 0.9, 1.52309),
    (0.0, 0.96, 1.38417),
    (0.0, 0.33, 1.38417),
    (0.0, 0.71, 1.50635),
    (0.0, 0.2, 1.50635),  # 10
    (0.0, 0.55, 1.52309),
    (0.0, 0.75, None),
    (-10.995, 1.2, 1.63775),
    (10.447, 1.8, 1.52855),
    (-7.641, 0.16, None),  # 15
    (5.6636, 2.5, 1.63775),
    (3.2393, 3.5, 1.43875),
    (-33.764, 0.445, None),
    (3.9251, 2.28, 1.52855),
    (-17.675, 0.16, None),  # 20
    (3.045, 2.1, 1.52855),
    (-2.7205, 0.9, 1.883),
    (3.1645, 0.54705, None),
    (0.0, 0.17, 1.51112),  # 24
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
