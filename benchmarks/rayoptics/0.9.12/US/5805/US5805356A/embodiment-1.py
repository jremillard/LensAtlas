"""Unit magnification lithography lens with a concave mirror (Dyson type), NA 0.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 6.2  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 41.3, 1.60101),  # 1
    (0.0, 8.0, 1.46674),
    (0.0, 0.3, None),
    (0.0, 14.0, 1.46674),
    (-65.02, 11.8, 1.7294),  # 5
    (-79.86, 1.3, None),
    (-79.41, 43.08, 1.6443),
    (-120.57, 373.41, None),
    (-500.0, -373.41, "mirror"),
    (-120.57, -43.08, 1.6443),  # 10
    (-79.41, -1.3, None),
    (-79.86, -11.8, 1.7294),
    (-65.02, -14.0, 1.46674),
    (0.0, -0.3, None),
    (0.0, -8.0, 1.46674),  # 15
    (0.0, -41.3, 1.60101),
    (0.0, -6.2, None),  # 17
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
