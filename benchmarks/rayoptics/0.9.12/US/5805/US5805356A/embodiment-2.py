"""Unit magnification lithography lens with a concave mirror (Dyson type), NA 0.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 6.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 40.0, 1.7294),  # 1
    (0.0, 15.5, 1.52667),
    (-54.27, 32.65, 1.6443),
    (-77.46, 2.0, None),
    (-78.69, 34.23, 1.7294),  # 5
    (-124.94, 323.54, None),
    (-452.0, -323.54, "mirror"),
    (-124.94, -34.23, 1.7294),
    (-78.69, -2.0, None),
    (-77.46, -32.65, 1.6443),  # 10
    (-54.27, -15.5, 1.52667),
    (0.0, -40.0, 1.7294),
    (0.0, -6.0, None),  # 13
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
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
