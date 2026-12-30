"""Unit magnification lithography lens with a concave mirror (Dyson type), NA 0.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 11.41  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 49.39, 1.60101),  # 1
    (0.0, 7.98, 1.46674),
    (0.0, 0.34, None),
    (0.0, 16.54, 1.46674),
    (-76.02, 10.27, 1.7294),  # 5
    (-98.3, 8.21, None),
    (-98.07, 27.21, 1.6443),
    (-138.44, 408.88, None),
    (-339.6, 11.41, 1.7294),
    (-342.27, 14.29, None),  # 10
    (-570.31, -14.29, "mirror"),
    (-342.27, -11.41, 1.7294),
    (-339.6, -408.88, None),
    (-138.44, -27.21, 1.6443),
    (-98.07, -8.21, None),  # 15
    (-98.3, -10.27, 1.7294),
    (-76.02, -16.54, 1.46674),
    (0.0, -0.34, None),
    (0.0, -7.98, 1.46674),
    (0.0, -49.39, 1.60101),  # 20
    (0.0, -11.41, None),  # 21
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
