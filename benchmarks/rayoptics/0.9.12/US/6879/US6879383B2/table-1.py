"""Dyson lithography lens, same size, NA 0.15, field height 78 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 404.656  # nm
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 7.5508  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 80.0, 1.619849),  # 1
    (0.0, 72.0, 1.469617),
    (-152.349, 65.0, 1.606703),
    (-191.736, 103.0, 1.550556),
    (-324.105, 872.4649, None),  # 5
    (-1197.321, -872.4649, "mirror"),
    (-324.105, -103.0, 1.550556),
    (-191.736, -65.0, 1.606703),
    (-152.349, -72.0, 1.469617),
    (0.0, -80.0, 1.619849),  # 10
    (0.0, -7.5508, None),  # 11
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
