"""Camera lens, 11 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (346.939, 16.61, 1.67025),  # 1
    (1632.653, 0.78, None),
    (193.878, 15.84, 1.77279),
    (60.943, 13.27, None),
    (120.408, 5.14, 1.6968),  # 5
    (60.31, 14.65, None),
    (239.559, 27.71, 1.66755),
    (-2487.845, 0.41, None),
    (152.959, 4.37, 1.6968),
    (91.073, 8.49, None),  # 10
    (121.633, 29.39, 1.7495),
    (-906.759, 10.49, None),
    (-1791.461, 15.84, 1.56384),
    (-90.808, 18.61, None),
    (-112.057, 9.51, 1.74443),  # 15
    (-91.073, 3.18, 1.80518),
    (220.816, 5.55, None),
    (-676.045, 13.47, 1.7443),
    (-87.347, 0.41, None),
    (808.163, 14.65, 1.6968),  # 20
    (-190.857, 157.468667, None),  # 21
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
