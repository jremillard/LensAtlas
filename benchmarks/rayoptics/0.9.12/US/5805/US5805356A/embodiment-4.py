"""Unit magnification lithography lens with a concave mirror (Dyson type), NA 0.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 13.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 43.3, 1.60101),  # 1
    (0.0, 7.0, 1.46674),
    (0.0, 0.3, None),
    (0.0, 14.5, 1.46674),
    (-68.58, 9.0, 1.7294),  # 5
    (-93.81, 7.2, None),
    (-92.62, 36.83, 1.6443),
    (-120.75, 224.94, None),
    (600.0, 10.0, 1.7294),
    (599.06, 140.0, None),  # 10
    (-500.0, -140.0, "mirror"),
    (599.06, -10.0, 1.7294),
    (600.0, -224.94, None),
    (-120.75, -36.83, 1.6443),
    (-92.62, -7.2, None),  # 15
    (-93.81, -9.0, 1.7294),
    (-68.58, -14.5, 1.46674),
    (0.0, -0.3, None),
    (0.0, -7.0, 1.46674),
    (0.0, -43.3, 1.60101),  # 20
    (0.0, -13.0, None),  # 21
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
