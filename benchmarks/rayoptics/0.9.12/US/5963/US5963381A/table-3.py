"""Camera lens, 5 elements, 5.7 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.29  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (49.655, 0.7, 1.59143),  # 1
    (3.436, 0.88, None),
    (-30.27, 2.13, 1.80401),
    (-6.428, 4.06, None),
    (29.858, 2.0, 1.71615),  # 5
    (-7.06, 0.17, None),
    (33.334, 0.7, 1.85503),
    (5.579, 0.29, None),
    (10.655, 2.47, 1.71615),
    (-9.174, 4.16, None),  # 10
    (0.0, 4.15, 1.51872),
    (0.0, -0.003736, None),  # 12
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
