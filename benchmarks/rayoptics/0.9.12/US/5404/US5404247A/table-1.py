"""Laser scanning lens, 7 elements, 250 mm, f/10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 514.5  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-98.6, 20.0, 1.61072),  # 1
    (-173.44, 0.5, None),
    (-4068.6, 15.0, 1.60732),
    (442.18, 6.0, None),
    (2384.4, 22.0, 1.61199),  # 5
    (315.7, 10.0, None),
    (-989.38, 30.0, 1.71908),
    (-233.54, 2.5, None),
    (282.21, 40.0, 1.71908),
    (-233.54, 21.69, None),  # 10
    (289.87, 40.0, 1.71908),
    (-289.87, 2.5, None),
    (-233.54, 20.0, 1.7286),
    (205.98, 50.0, None),
    (0.0, 40.0, 1.52049),  # 15
    (0.0, 160.9575, None),  # 16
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
out["h_0p5deg"] = None  # this program cannot calculate it
out["h_2p5deg"] = None  # this program cannot calculate it
out["h_5p5deg"] = None  # this program cannot calculate it
out["h_8p5deg"] = None  # this program cannot calculate it
out["h_10p5deg"] = None  # this program cannot calculate it
out["h_11p5deg"] = None  # this program cannot calculate it
print(json.dumps(out))
