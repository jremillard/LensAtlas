"""Endoscope objective, 6 elements, 0.967 mm, f/2.987. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.048  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.5828, 1.88815),  # 1
    (1.38, 1.2587, None),
    (-3.9557, 1.8182, 1.85504),
    (-3.6853, 0.4429, None),
    (0.0, 0.9324, 1.49357),  # 5
    (0.0, 0.4196, None),
    (0.0, 0.0699, None),
    (0.0, 0.2331, None),
    (8.3963, 1.7716, 1.83932),
    (-5.4522, 0.2564, None),  # 10
    (5.2308, 1.8182, 1.73234),
    (-1.958, 0.7459, 1.93429),
    (-22.1492, 0.8858, None),
    (3.4615, 1.1655, 1.51825),
    (0.0, 0.0233, 1.515),  # 15
    (0.0, 0.8159, 1.507),  # 16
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
