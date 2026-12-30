"""Wynne-Dyson 1:1 lens for chip making, NA 0.30. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it
DISTANCE = 0.39  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 20.0, 1.55663),  # 1
    (0.0, 5.0, 1.52241),
    (-20.41, 4.3, 1.60328),
    (-37.74, 6.8, 1.58304),
    (-37.88, 70.2, None),  # 5
    (-108.57, 8.0, 1.55663),
    (-125.73, 10.4, 1.61989),
    (-125.05, -10.4, "mirror"),
    (-125.73, -8.0, 1.55663),
    (-108.57, -70.2, None),  # 10
    (-37.88, -6.8, 1.58304),
    (-37.74, -4.3, 1.60328),
    (-20.41, -5.0, 1.52241),
    (0.0, -20.0, 1.55663),
    (0.0, -0.39, None),  # 15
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
out["magnification"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))
