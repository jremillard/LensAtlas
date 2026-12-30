"""Endoscope objective, 6 elements, 1.038 mm, f/3.975. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.052  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.4476, 1.88815),  # 1
    (1.3211, 0.8682, None),
    (-4.7713, 0.8238, 1.93429),
    (-3.3911, 0.5791, None),
    (0.0, 0.8909, 1.515),  # 5
    (0.0, 0.0668, None),
    (0.0, 0.372, None),
    (9.3689, 1.6091, 1.88815),
    (-3.5637, 0.2222, None),
    (4.0031, 1.5583, 1.69979),  # 10
    (-1.8967, 0.5587, 1.93429),
    (0.0, 0.5663, None),
    (3.3105, 1.0022, 1.51825),
    (0.0, 0.0223, 1.515),
    (0.0, 0.7795, 1.507),  # 15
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
