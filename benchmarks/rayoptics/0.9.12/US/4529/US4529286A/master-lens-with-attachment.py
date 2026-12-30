"""Camera lens with a beam splitter behind it, 55 mm, f/1.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (33.79, 4.5, 1.78472),  # 1
    (130.283, 0.15, None),
    (21.458, 6.59, 1.60311),
    (349.306, 1.3, 1.78472),
    (14.989, 6.6, None),  # 5
    (0.0, 6.4, None),
    (-15.134, 1.65, 1.72875),
    (-490.538, 5.6, 1.8061),
    (-20.316, 0.15, None),
    (246.577, 3.23, 1.8061),  # 10
    (-48.6843, 1.131, None),
    (-39.3435, 1.5, 1.78472),
    (107.0696, 1.3171, None),
    (0.0, 14.0, 1.51633),
    (0.0, 1.2, None),  # 15
    (-301.8584, 5.2, 1.7725),
    (-45.4806, 0.15, None),
    (-135.026, 5.0, 1.8061),
    (-46.1049, 38.21494, None),  # 19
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
radius, thickness, index = ROWS[11]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)]))
print(json.dumps(out))
