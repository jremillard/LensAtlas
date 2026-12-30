"""Optical disc lens, NA 0.53, 5 lenses with a long working distance. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 780.0  # nm
STOP = 4
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.6286, 0.3458, 1.76583),  # 1
    (20.7836, 0.3834, None),
    (-1.4538, 0.3811, 1.68438),
    (0.0, 0.3952, None),
    (21.095, 0.3811, 1.76583),  # 5
    (-3.227, 0.1153, None),
    (4.1541, 0.3482, 1.76583),
    (-4.3971, 0.0235, None),
    (0.7652, 0.3529, 1.76583),
    (1.4538, 0.42283, None),  # 10
    (0.0, 0.2823, 1.51633),  # 11
]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["focal_first"] = focal_length(build(ROWS[0:2]))
out["focal_front"] = focal_length(build(ROWS[0:4]))
out["focal_last"] = focal_length(build(ROWS[4:10]))
out["focus_without_disc"] = None  # this program cannot calculate it
print(json.dumps(out))
