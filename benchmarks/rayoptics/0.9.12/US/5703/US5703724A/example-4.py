"""Endoscope objective, 0.5 mm, F/5.6, 119 degrees, four single lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.025  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (19.2005, 0.2501, 1.883),  # 1
    (0.3785, 0.2302, None),
    (111.4488, 1.0768, 1.80518),
    (0.0, 0.0357, None),
    (0.0, 0.4623, 1.6968),  # 5
    (-0.7769, 0.0948, None),
    (3.2396, 0.4535, 1.6968),
    (-6.6209, 0.5, None),
    (0.0, 1.5, 1.5592),
    (0.0, 0.105, None),  # 10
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
