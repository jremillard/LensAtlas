"""Endoscope objective, 4 elements, 1.063 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.053  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.4483, 1.883),  # 1
    (0.7634, 0.934, None),
    (7.0411, 1.4944, 1.713),
    (-1.5841, 0.0872, None),
    (0.0, 0.3645, None),  # 5
    (0.0, 0.7721, 1.514),
    (0.0, 0.1245, None),
    (3.0374, 1.0336, 1.6968),
    (-1.3163, 0.3238, 1.84666),
    (-6.8892, 0.9373, None),  # 10
    (0.0, 0.6227, 1.51633),
    (0.0, 0.934, 1.53172),
    (0.0, -0.02716341, None),  # 13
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
