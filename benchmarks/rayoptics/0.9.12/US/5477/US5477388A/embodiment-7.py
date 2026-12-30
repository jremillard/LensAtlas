"""Camera lens, 10 elements, 100 mm, f/2.8. RayOptics 0.9.12.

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
    (733.445, 5.464, 1.77279),  # 1
    (96.873, 109.289, None),
    (226.711, 26.719, 1.77279),
    (96.883, 109.289, 1.59507),
    (1255.857, 1.639, None),  # 5
    (123.439, 43.715, 1.60342),
    (245.521, 16.393, None),
    (330.203, 19.672, 1.57501),
    (-61.987, 10.928, 1.7481),
    (-477.301, 10.928, None),  # 10
    (-462.429, 26.229, 1.80411),
    (-99.306, 5.464, 1.80518),
    (275.371, 10.928, None),
    (-249.244, 14.754, 1.62041),
    (-104.473, 1.092, None),  # 15
    (327.801, 19.13, 1.62041),
    (-210.719, 206.01, None),  # 17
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
