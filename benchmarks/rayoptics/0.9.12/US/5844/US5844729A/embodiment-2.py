"""Wide-angle lens, 11 elements, 100 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K
    2: (-0.95,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (902.61, 11.76, 1.694),  # 1
    (62.22, 60.14, None),
    (212.63, 111.12, 1.6727),
    (-187.6, 6.53, 1.80218),
    (42.56, 42.49, 1.86994),  # 5
    (464.02, 0.65, None),
    (117.6, 29.41, 1.51823),
    (-56.03, 11.11, 1.76684),
    (-189.13, 5.23, None),
    (0.0, 20.92, None),  # 10
    (-273.21, 25.82, 1.56384),
    (-46.45, 12.42, 1.80454),
    (-93.09, 0.65, None),
    (-172.81, 21.56, 1.86994),
    (204.97, 35.94, 1.48749),  # 15
    (-104.29, 0.65, None),
    (5450.0, 24.84, 1.62041),
    (-187.93, 246.9, None),  # 18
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
