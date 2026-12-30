"""Camera lens, 17 elements, 8.33 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.42  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (42.74, 2.01, 1.8348),  # 1
    (25.95, 6.24, None),
    (98.48, 1.91, 1.804),
    (34.93, 4.04, None),
    (1581.61, 1.8, 1.80609),  # 5
    (66.98, 7.53, None),
    (-125.37, 4.86, 1.80439),
    (-35.98, 6.58, None),
    (164.54, 1.7, 1.497),
    (29.37, 6.51, None),  # 10
    (-4385.71, 8.17, 1.54814),
    (-16.22, 1.88, 1.497),
    (-115.13, 24.7, None),
    (-30.36, 1.8, 1.8348),
    (21.8, 6.12, 1.6727),  # 15
    (-39.81, 6.77, None),
    (0.0, 22.0, None),
    (81.13, 8.35, 1.48749),
    (-47.34, 0.64, None),
    (165.62, 1.9, 1.88299),  # 20
    (35.11, 7.13, 1.497),
    (-98.31, 1.0, None),
    (89.92, 1.9, 1.88299),
    (36.91, 6.11, 1.497),
    (-123.2, 0.12, None),  # 25
    (35.97, 5.71, 1.497),
    (-221.23, 5.0, None),
    (0.0, 33.0, 1.60859),
    (0.0, 13.2, 1.5168),
    (0.0, 5.496132, None),  # 30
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
out["bf_air"] = None  # this program cannot calculate it
print(json.dumps(out))
