"""Headset eyepiece, 7 elements, 18.43 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.92  # no value depends on it

ASPHERES = {  # surface: K
    3: (-6.146571,),
    4: (-1238.406,),
    5: (250.3185,),
    6: (-3.498216,),
    7: (2222.581,),
    8: (-816.3275,),
    9: (-303.324,),
    10: (-1.952561,),
    11: (35.5017,),
    12: (-100.3201,),
    13: (-3.264508,),
    14: (-1.740125,),
    15: (-2.969822,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 15.8, None),  # 1
    (0.0, 3.407723, 1.7433),
    (-14.87849, 0.12, None),
    (22076.84, 6.088057, 1.7433),
    (-260.0417, 2.800673, None),  # 5
    (-7.735551, 2.726589, 1.6422),
    (768.164, 0.13, None),
    (-114.8729, 2.1, 1.63973),
    (107.0679, 0.12, None),
    (17.04604, 9.0, 1.81),  # 10
    (-106.709, 0.12, None),
    (53.23379, 2.0, 1.6422),
    (46.53978, 0.12, None),
    (8.003615, 4.562981, 1.81),
    (10.86173, 5.874754, None),  # 15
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
