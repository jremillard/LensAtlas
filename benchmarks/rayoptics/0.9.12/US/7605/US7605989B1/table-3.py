"""Folded phone camera lens with a prism and a micromirror focus, f/2.8, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K
    1: (2.31123,),
    3: (-4.53878,),
    4: (-4.21298,),
    5: (-2.48441,),
    6: (-1.19719,),
    7: (-2.10327,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1.93102, 0.3902, 1.53199),  # 1
    (0.0, 0.48775, 1.53199),
    (-0.42744, 0.04762, None),
    (0.49031, 0.18171, 1.73534),
    (0.21264, 0.08061, None),  # 5
    (1.14783, 0.29265, 1.5258),
    (-0.63617, 0.35118, None),
    (0.0, 0.3902, None),  # 8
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
