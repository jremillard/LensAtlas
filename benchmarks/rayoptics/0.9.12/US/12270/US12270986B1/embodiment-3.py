"""Eyepiece, 7 elements, 15.88 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.79  # no value depends on it

ASPHERES = {  # surface: K
    2: (-4.807878,),
    3: (238.1653,),
    4: (204.8622,),
    5: (-3.963813,),
    6: (-530.5521,),
    7: (-210.7031,),
    8: (598.411,),
    9: (-1.21986,),
    10: (37.82796,),
    11: (-54.86337,),
    12: (-598.3214,),
    13: (-1.405585,),
    14: (-1.416162,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 4.899303, 1.820795),  # 1
    (-12.37536, 0.1, None),
    (-1692.465, 5.481465, 1.755002),
    (-227.6345, 2.728731, None),
    (-6.814918, 1.87498, 1.808108),  # 5
    (3061.788, 0.4545765, None),
    (-131.2307, 1.687002, 1.632785),
    (357.9415, 0.4729375, None),
    (20.37012, 6.771602, 1.816001),
    (-100.9181, 0.450262, None),  # 10
    (25.46325, 1.986726, 1.900696),
    (55.00985, 0.5003313, None),
    (8.701926, 6.266303, 1.772501),
    (12.94807, 2.968033, None),  # 14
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
