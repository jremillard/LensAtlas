"""Camera lens, 7 elements, 68 mm, f/7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (11.02, 3.93, 1.78831),  # 1
    (24.66, 1.08, None),
    (-44.1, 1.3, 1.584),
    (9.35, 1.93, None),
    (18.26, 2.15, 1.4914),  # 5
    (-18.26, 1.1, None),
    (0.0, 1.7, None),
    (-500.0, 1.85, 1.584),
    (-25.0, 0.93, None),
    (-25.26, 1.0, 1.85),  # 10
    (30.54, 0.72, None),
    (19.34, 2.59, 1.5927),
    (-13.37, 1.05, None),
    (-11.77, 0.67, 1.805),
    (-369.65, 35.271858, None),  # 15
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
