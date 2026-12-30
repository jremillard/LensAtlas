"""Headset eyepiece, 7 elements, 14.42 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.72  # no value depends on it

ASPHERES = {  # surface: K
    3: (-6.146571,),
    4: (599.5886,),
    5: (234.969,),
    6: (-4.917852,),
    7: (599.5992,),
    8: (-251.0632,),
    9: (-115.0723,),
    10: (-1.590163,),
    11: (34.19842,),
    12: (-22.22202,),
    13: (-3.16313,),
    14: (-1.299423,),
    15: (-2.95842,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 12.0, None),  # 1
    (0.0, 3.519229, 1.816),
    (-14.87849, -0.04351009, None),
    (-13359.92, 5.091264, 1.7725),
    (-220.8773, 1.904114, None),  # 5
    (-9.924054, 1.979959, 1.66059),
    (380.5623, 0.5033695, None),
    (-256.5127, 1.873974, 1.6328),
    (67.84433, 0.4999981, None),
    (17.19303, 8.190154, 1.72916),  # 10
    (-102.932, 0.4875132, None),
    (25.32451, 2.051925, 2.0017),
    (25.23753, 0.473796, None),
    (9.059042, 6.5858, 1.883),
    (12.60061, 2.57945, None),  # 15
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
