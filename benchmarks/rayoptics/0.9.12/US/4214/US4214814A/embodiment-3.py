"""Camera lens, 8 elements, 98.672 to 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d15
    1: (5.88, 51.87626),
    2: (10.59, 45.21843),
}


def rows(d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (71.0, 8.24, 1.713),  # 1
        (298.0, 0.12, None),
        (38.382, 11.76, 1.67),
        (69.065, 2.94, None),
        (126.921, 3.76, 1.733),  # 5
        (30.84, 17.65, None),
        (-44.129, 2.35, 1.6645),
        (99.881, 7.06, 1.67),
        (-199.402, 0.24, None),
        (96.485, 5.88, 1.7106),  # 10
        (-46.007, d11, None),
        (-33.648, 3.29, 1.5762),
        (-61.806, 0.12, None),
        (-225.224, 5.88, 1.6935),
        (-89.867, d15, None),  # 15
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
print(json.dumps(out))
