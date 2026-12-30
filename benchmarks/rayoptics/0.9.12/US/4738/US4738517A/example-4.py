"""Copying lens, 8 elements, 100 mm, f/10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (20.423, 4.969, 1.741),  # 1
    (26.681, 0.113, None),
    (17.448, 2.0, 1.71736),
    (13.949, 5.115, None),
    (92.403, 2.051, 1.4645),  # 5
    (-111.971, 2.762, 1.6393),
    (370.106, 3.08, None),
    (0.0, 3.08, None),
    (-370.106, 2.762, 1.6393),
    (111.971, 2.051, 1.4645),  # 10
    (-92.403, 5.115, None),
    (-13.949, 2.0, 1.71736),
    (-17.448, 0.113, None),
    (-26.681, 4.969, 1.741),
    (-20.423, 178.977664, None),  # 15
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
