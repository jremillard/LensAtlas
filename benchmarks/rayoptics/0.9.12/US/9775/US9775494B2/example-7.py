"""Endoscope objective, 4 elements, 1 mm, f/3.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.6047, 1.883),  # 1
    (1.4045, 0.986, None),
    (0.0, 0.6047, 1.51633),
    (0.0, 0.0605, None),
    (0.0, 3.5027, 1.8061),  # 5
    (0.0, 0.0, None),
    (0.0, 0.215, None),
    (4.1478, 1.3511, 1.755),
    (-4.1478, 0.0907, None),
    (0.0, 0.907, 1.521),  # 10
    (0.0, 0.1209, None),
    (2.4738, 1.6527, 1.58913),
    (-1.6436, 0.4535, 1.92286),
    (-16.3751, 0.6376, None),
    (0.0, 0.5291, 1.51633),  # 15
    (0.0, 0.0151, 1.513),
    (0.0, 0.6047, 1.61062),
    (0.0, -0.044701, None),  # 18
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
