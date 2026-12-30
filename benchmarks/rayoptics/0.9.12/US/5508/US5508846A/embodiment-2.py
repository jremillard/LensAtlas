"""Night vision objective, 60 degrees, F/1.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 721.27  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K
    2: (-1.62675,),
    4: (2.062159,),
    14: (6.855833,),
    15: (-0.474816,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-25.8581, 5.5, 1.687598),  # 1
    (-25.83764, 0.1, None),
    (16.9671, 2.0166, 1.725042),
    (19.29467, 3.0697, None),
    (0.0, 0.1, None),  # 5
    (1241.4592, 1.4, 1.727984),
    (16.1366, 6.1723, 1.778378),
    (-34.7865, 0.1, None),
    (36.8618, 7.6698, 1.712596),
    (-21.258, 0.1, None),  # 10
    (-36.045, 1.4348, 1.72724),
    (24.699, 0.9369, None),
    (52.1087, 6.8612, 1.712596),
    (-35.86489, 2.8223, None),
    (-10.5141, 1.4, 1.662426),  # 15
    (-158.2766, 1.0, None),
    (0.0, 4.5, 1.483772),  # 17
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
