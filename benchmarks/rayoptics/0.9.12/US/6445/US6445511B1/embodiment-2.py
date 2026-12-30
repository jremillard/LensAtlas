"""Telephoto lens, 8 elements, 1 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.4457, 0.06373, 1.497),  # 1
    (-3.8818, 0.0041, None),
    (0.2791, 0.04598, 1.618),
    (-1.688, 0.01676, 1.65412),
    (0.365, 0.00354, None),  # 5
    (0.1756, 0.01742, 1.72342),
    (0.1476, 0.0479, None),
    (0.4521, 0.02395, 1.6727),
    (-1.0754, 0.01437, 1.83481),
    (0.3345, 0.13012, None),  # 10
    (0.0, 0.04208, None),
    (-0.2921, 0.01197, 1.6134),
    (0.443, 0.0187, None),
    (0.7211, 0.05253, 1.713),
    (-0.2671, 0.52566, None),  # 15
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
