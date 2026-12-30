"""Illumination lens of a liquid crystal projector, relay with Fresnel lens, 6 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K
    13: (-0.522915,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-32.69262, 6.85, 1.51633),  # 1
    (-10.85098, 0.49, None),
    (49.53348, 6.0, 1.51633),
    (-26.49604, 16.82464, None),
    (0.0, 18.37176, None),  # 5
    (222.0438, 6.0, 1.51633),
    (-47.17275, 0.2, None),
    (111.8037, 6.5, 1.51633),
    (-37.94266, 1.67, None),
    (-27.35538, 2.0, 1.620041),  # 10
    (3803.131, 80.96, None),
    (0.0, 2.5, 1.49171),
    (-56.75, 114.718, None),  # 13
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
out["f1"] = focal_length(build(ROWS[0:4], first=1))
print(json.dumps(out))
