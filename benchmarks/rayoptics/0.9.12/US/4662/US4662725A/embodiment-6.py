"""Wide endoscope objective F/3.714 with an aspheric surface in front. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K
    4: (-5.0,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.8648, 0.4533, 1.883),  # 1
    (1.712, 0.5359, None),
    (-261.1516, 0.4946, 1.49109),
    (1.2965, 2.2278, None),
    (15.9398, 0.8254, 1.80518),  # 5
    (-2.5723, 0.3875, 1.56873),
    (-138.3595, 0.2887, None),
    (0.0, 0.0495, None),
    (-5.7387, 1.0717, 1.58913),
    (-1.0684, 1.0305, 1.66998),  # 10
    (-3.7527, 1.3339, None),
    (35.2935, 0.9481, 1.8061),
    (-4.3149, 0.1237, None),
    (3.507, 1.5664, 1.60311),
    (-3.507, 0.4946, 1.80518),  # 15
    (5.8277, 2.0544, None),
    (0.0, 0.5771, 1.56384),
    (0.0, -0.0250856, None),  # 18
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
