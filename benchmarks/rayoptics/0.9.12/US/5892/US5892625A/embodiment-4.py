"""Relay for a rigid endoscope with a long lens made of liquid, 1:1, NA 0.058. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 0.009  # of the object

ASPHERES = {  # surface: K
    1: (-0.45048,),
    4: (-0.45048,),
    6: (-0.45048,),
    9: (-0.45048,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.446, 0.983, 1.4938),  # 1
    (-32.398, 29.742, 1.5827),
    (32.398, 0.983, 1.4938),
    (-9.446, 0.084, None),
    (0.0, 0.084, None),  # 5
    (9.446, 0.983, 1.4938),
    (-32.398, 29.742, 1.5827),
    (32.398, 0.983, 1.4938),
    (-9.446, 0.009, None),  # 9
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
