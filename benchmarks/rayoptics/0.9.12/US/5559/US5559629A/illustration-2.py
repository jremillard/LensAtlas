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
    11: (-0.06093758,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 6.35, 1.47621),  # 1
    (0.0, 0.381, None),
    (0.0, 144.12214, 1.47621),
    (0.0, 0.381, None),
    (-9762.50016, 50.2412, 1.47621),  # 5
    (-178.54676, 0.20574, None),
    (-178.3842, 30.4673, 1.55042),
    (-403.9489, 264.24382, None),
    (-1256.46688, 38.1, 1.65053),
    (-1066.99558, 826.0461, None),  # 10
    (-1389.04726, -826.0461, "mirror"),
    (-1066.99558, -38.1, 1.65053),
    (-1256.46688, -264.24382, None),
    (-403.9489, -30.4673, 1.55042),
    (-178.3842, -0.20574, None),  # 15
    (-178.54676, -50.2412, 1.47621),
    (-9762.50016, -0.381, None),
    (0.0, -144.12214, 1.47621),
    (0.0, -0.381, None),
    (0.0, -6.35, 1.47621),  # 20
    (0.0, -33.02, None),  # 21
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
