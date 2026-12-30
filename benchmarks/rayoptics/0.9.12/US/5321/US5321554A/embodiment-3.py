"""Wide-angle lens, 12 elements, 100 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K
    2: (-1.0,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1333.575, 9.868, 1.7481),  # 1
    (106.71, 98.305, None),
    (221.38, 23.026, 1.713),
    (138.762, 106.382, 1.59507),
    (923.259, 1.315, None),  # 5
    (192.744, 9.868, 1.6516),
    (109.801, 32.894, None),
    (187.842, 16.447, 1.7481),
    (88.457, 132.099, 1.62004),
    (356.513, 1.315, None),  # 10
    (139.6, 13.157, 1.5168),
    (348.181, 24.342, None),
    (178.124, 19.736, 1.5168),
    (-108.565, 6.578, 1.79668),
    (311.912, 11.184, None),  # 15
    (-2911.027, 4.605, 1.80384),
    (158.548, 34.21, 1.5168),
    (-112.805, 1.315, None),
    (342.313, 29.605, 1.5168),
    (-239.277, 258.613, None),  # 20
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
        if i in ASPHERES:
            sm.ifcs[sm.cur_surface].profile = Conic(r=radius, cc=ASPHERES[i][0])
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
