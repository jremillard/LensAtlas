"""Camera lens, 5 elements, 5.36 mm, f/2.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K
    7: (-3.447987,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (31.76, 5.0, 1.691),  # 1
    (6.61, 5.65, None),
    (-10.96, 4.0, 1.62004),
    (-8.99, 15.0, None),
    (0.0, 1.59, None),  # 5
    (6.91, 3.0, 1.728),
    (-11.4169587505, 1.0, None),
    (-6.33, 1.89, 1.782),
    (6.33, 0.84, None),
    (24.51, 2.35, 1.7998),  # 10
    (-6.51, 3.28, None),
    (0.0, 3.02, 1.5443),
    (0.0, 1.5, None),
    (0.0, 0.76, 1.53338),
    (0.0, 0.77, None),  # 15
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
out["bf_glassfree"] = None  # this program cannot calculate it
print(json.dumps(out))
