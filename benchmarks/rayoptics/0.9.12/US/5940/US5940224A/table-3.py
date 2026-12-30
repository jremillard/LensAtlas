"""Lens for a wide band infrared camera, 5 elements, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K
    1: (-0.126163,),
    7: (-0.628128,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (104.84783, 28.3, 2.25231),  # 1
    (605.71641, 5.507107, None),
    (5790.06711, 10.0, 2.5142),
    (197.77724, 7.099669, None),
    (134.42742, 10.0, 1.675088),  # 5
    (97.19013, 45.264695, None),
    (81.69827, 10.0, 2.25231),
    (112.88156, 9.057795, None),
    (99.68424, 9.0, 2.25231),
    (334.80216, 5.810309, None),  # 10
    (0.0, 3.0, 2.25231),
    (0.0, 4.0, None),
    (0.0, 3.0, 2.25231),
    (0.0, 3.9, None),
    (0.0, 19.1, None),  # 15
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
