"""Eyepiece of a single-lens reflex camera with its prism, 2 elements and a cover plate, 63.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K
    5: (-1.6,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 77.6909, 1.6335),  # 1
    (0.0, 1.7, None),
    (-138.227, 1.0, 1.64769),
    (42.111, 2.6, None),
    (21.7, 4.5, 1.5168),  # 5
    (-44.073, 2.2, None),
    (250.0, 0.8, 1.5168),
    (147.9, 18.0, None),
    (0.0, 0.0, None),  # 9
]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            sm.ifcs[sm.cur_surface].profile = Conic(r=radius, cc=ASPHERES[first + i - 1][0])
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
out["f_eyepiece"] = focal_length(build(ROWS[2:8], first=3))
print(json.dumps(out))
