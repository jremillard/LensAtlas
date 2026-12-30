"""Telephoto lens, 9 elements, 105 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (90.4, 4.3, 1.6935),  # 1
    (-3813.438, 5.9, None),
    (33.123, 6.0, 1.6935),
    (85.727, 1.1, None),
    (159.577, 2.0, 1.64831),  # 5
    (27.507, 25.89, None),
    (-29.1, 2.0, 1.62588),
    (-420.0, 7.5, 1.6968),
    (-42.4, 0.1, None),
    (255.0, 4.3, 1.6935),  # 10
    (-65.844, 1.89, None),
    (-92.055, 3.5, 1.80458),
    (-54.837, 12.1, None),
    (-40.908, 2.0, 1.79631),
    (83.322, 1.0, None),  # 15
    (98.0, 6.0, 1.74443),
    (-86.014, 44.83391, None),  # 17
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
