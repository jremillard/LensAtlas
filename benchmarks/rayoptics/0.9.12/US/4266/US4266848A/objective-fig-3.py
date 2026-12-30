"""Night vision objective, 7 elements, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K
    12: (1.032,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (81.82, 16.0, 1.81265),  # 1
    (362.88, 0.4, None),
    (56.89, 23.99, 1.74795),
    (-144.99, 2.8, 1.92765),
    (37.48, 14.0, None),  # 5
    (0.0, 6.0, None),
    (-49.89, 2.8, 1.70587),
    (-168.03, 11.8, 1.74795),
    (-50.89, 7.2, None),
    (72.15, 16.0, 1.79227),  # 10
    (173.55, 12.0, None),
    (67.62, 23.99, 1.52458),
    (86.67, 16.0, None),
    (0.0, 0.0, None),  # 14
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
