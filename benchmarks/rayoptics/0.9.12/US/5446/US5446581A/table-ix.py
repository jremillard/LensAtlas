"""Wide-angle infrared lens with a cold stop, f = 6 mm, F/0.7, field 120 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K
    3: (9.118296,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (62.41336, 2.5, 4.003073),  # 1
    (32.07998, 60.0, None),
    (-82.42941, 3.0, 4.003073),
    (-74.76767, 34.0, None),
    (-64.26079, 5.0, 4.003073),  # 5
    (-53.56433, 1.0, None),
    (38.22219, 5.0, 4.003073),
    (53.00037, 8.0, None),
    (0.0, 17.435026, None),  # 9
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
