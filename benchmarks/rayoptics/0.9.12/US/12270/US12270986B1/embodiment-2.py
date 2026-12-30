"""Headset eyepiece, 7 elements, 23.53 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K
    3: (-6.142025,),
    4: (-600.0,),
    5: (219.7358,),
    6: (-7.413937,),
    7: (475.887,),
    8: (-242.9395,),
    9: (50.14229,),
    10: (-1.210546,),
    11: (48.83982,),
    12: (-86.68603,),
    13: (600.0,),
    14: (-2.765948,),
    15: (-4.414588,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 12.8, None),  # 1
    (0.0, 3.885466, 1.69385),
    (-16.45194, 0.6670202, None),
    (-747.332, 6.341151, 1.6779),
    (-225.4723, 2.89298, None),  # 5
    (-13.52536, 2.439331, 1.6422),
    (548.7992, 1.523476, None),
    (-399.6486, 2.150289, 1.63973),
    (130.5086, 0.8724883, None),
    (26.39314, 6.178573, 1.69384),  # 10
    (-96.75791, 0.5660111, None),
    (54.70553, 3.591928, 1.7555),
    (-889.8934, 0.4919027, None),
    (8.805296, 4.562981, 1.6779),
    (6.59979, 5.690173, None),  # 15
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
