"""Scanner lens, 7 elements, 46.18 mm, magnification -1.254. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 60.8009  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (30.79565, 3.6, 1.59527),  # 1
    (-183.18135, 1.3, None),
    (17.10365, 6.1, 1.59527),
    (-99.906, 1.5, 1.65803),
    (7.8014, 2.8, 1.65532),  # 5
    (12.11638, 1.5, None),
    (0.0, 8.5, None),
    (-9.56086, 1.3, 1.65803),
    (113.747, 5.2, 1.59527),
    (-15.13224, 0.1, None),  # 10
    (-603.51073, 3.5, 1.72056),
    (-24.82567, 73.12531, None),  # 12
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["m"] = magnification(lens)
print(json.dumps(out))
