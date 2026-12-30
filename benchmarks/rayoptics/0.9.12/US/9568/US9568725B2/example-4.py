"""Endoscope objective, 6 elements, 1.091 mm, f/3.054. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.055  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.4485, 1.88815),  # 1
    (1.2941, 1.011, None),
    (0.0, 0.8909, 1.515),
    (0.0, 0.2636, None),
    (1.9246, 0.6927, 1.93429),  # 5
    (1.7733, 0.3211, None),
    (0.0, 0.0668, None),
    (0.0, 0.293, None),
    (4.9425, 1.1191, 1.82017),
    (-3.2375, 0.2221, None),  # 10
    (2.8952, 1.5588, 1.64129),
    (-1.7817, 0.5566, 1.93429),
    (171.5852, 0.5563, None),
    (3.117, 1.0022, 1.51825),
    (0.0, 0.0223, 1.515),  # 15
    (0.0, 0.7795, 1.507),  # 16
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
