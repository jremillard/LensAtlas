"""Wide-angle lens, 10 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (365.854, 46.49, 1.48749),  # 1
    (1140.959, 1.08, None),
    (174.465, 9.73, 1.834),
    (94.271, 36.93, None),
    (186.957, 8.65, 1.618),  # 5
    (91.877, 36.07, None),
    (236.259, 8.65, 1.618),
    (91.949, 22.87, None),
    (0.0, 8.11, 1.5168),
    (0.0, 22.87, None),  # 10
    (219.886, 82.5, 1.80518),
    (-253.545, 25.24, None),
    (578.573, 39.79, 1.64),
    (-108.865, 6.49, 1.84666),
    (252.722, 10.96, None),  # 15
    (-479.719, 18.71, 1.48749),
    (-123.94, 0.54, None),
    (-4178.124, 15.78, 1.57135),
    (-206.188, 1.08, None),
    (540.043, 16.44, 1.53172),  # 20
    (-468.648, 198.906, None),  # 21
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
