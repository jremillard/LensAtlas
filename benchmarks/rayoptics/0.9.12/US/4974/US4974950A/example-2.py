"""Camera lens, 9 elements, 300 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (178.73, 5.0, 1.6968),  # 1
    (-321.53, 0.54, None),
    (-219.65, 3.0, 1.5927),
    (300.5, 0.12, None),
    (78.43, 4.0, 1.6968),  # 5
    (137.83, 101.07, None),
    (460.33, 2.0, 1.755),
    (52.52, 0.49, None),
    (64.37, 4.0, 1.53256),
    (-136.83, 0.09, None),  # 10
    (-431.69, 2.0, 1.755),
    (125.79, 6.17, None),
    (54.81, 3.0, 1.589),
    (178.98, 19.23, None),
    (-42.33, 2.0, 1.66892),  # 15
    (-278.26, 17.4, None),
    (73.9, 3.0, 1.589),
    (-1160.89, 75.359244, None),  # 18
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
