"""Wide-angle lens, 12 elements, 100 mm, f/3.5. RayOptics 0.9.12.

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
    (981.73, 11.76, 1.694),  # 1
    (61.66, 60.13, None),
    (208.92, 124.19, 1.6727),
    (-186.82, 6.53, 1.84042),
    (42.28, 37.9, 1.86994),  # 5
    (38376.0, 0.65, None),
    (139.32, 37.52, 1.5168),
    (-70.18, 6.54, 1.78791),
    (-288.2, 3.27, None),
    (0.0, 22.34, None),  # 10
    (-126.04, 26.04, 1.5168),
    (-46.85, 5.23, 1.80411),
    (-76.22, 0.65, None),
    (4366.4, 21.57, 1.56384),
    (-131.52, 5.23, 1.86994),  # 15
    (192.24, 35.95, 1.4645),
    (-106.6, 0.65, None),
    (0.0, 24.84, 1.56384),
    (-198.5, 245.884087, None),  # 19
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
