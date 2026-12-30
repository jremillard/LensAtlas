"""Projection system with a concave mirror for printing circuits, same size as the mask. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 405.0  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 33.02  # of the object

ASPHERES = {  # surface: K
    11: (-0.08741893,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 6.35, 1.46958),  # 1
    (0.0, 0.381, None),
    (0.0, 157.48, 1.46958),
    (0.0, 0.381, None),
    (0.0, 55.88, 1.46958),  # 5
    (-189.8777, 1.16332, None),
    (-189.73038, 25.4, 1.55042),
    (-423.62374, 229.54742, None),
    (-1551.6733, 38.1, 1.65053),
    (-1193.27168, 829.62242, None),  # 10
    (-1374.07396, -829.62242, "mirror"),
    (-1193.27168, -38.1, 1.65053),
    (-1551.6733, -229.54742, None),
    (-423.62374, -25.4, 1.55042),
    (-189.73038, -1.16332, None),  # 15
    (-189.8777, -55.88, 1.46958),
    (0.0, -0.381, None),
    (0.0, -143.51, 1.46958),
    (0.0, -0.381, None),
    (0.0, -10.16, 1.46958),  # 20
    (3063.93342, -3.64236, None),
    (3030.30382, -10.16, 1.46958),
    (0.0, -29.34462, None),  # 23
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
out["bf"] = focus(lens)
print(json.dumps(out))
