"""Wide-angle lens, 10 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K
    2: (-1.0,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (736.951, 5.49, 1.77279),  # 1
    (99.559, 105.968, None),
    (227.925, 26.847, 1.77279),
    (86.498, 106.517, 1.60342),
    (848.627, 1.647, None),  # 5
    (159.826, 43.924, 1.60342),
    (-6698.393, 16.471, None),
    (-3216.17, 19.766, 1.57501),
    (-58.39, 10.981, 1.7481),
    (-210.44, 11.53, None),  # 10
    (-283.318, 28.002, 1.80411),
    (-104.074, 5.49, 1.80518),
    (333.225, 7.686, None),
    (-226.181, 14.824, 1.62041),
    (-93.959, 1.098, None),  # 15
    (458.139, 19.217, 1.62041),
    (-219.467, 205.941, None),  # 17
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            sm.ifcs[sm.cur_surface].profile = Conic(r=radius, cc=ASPHERES[first + i - 1][0])
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
