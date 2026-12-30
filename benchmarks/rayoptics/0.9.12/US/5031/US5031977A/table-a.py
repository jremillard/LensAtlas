"""Stepper lens for deep ultraviolet light with one mirror, NA 0.35, 1 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 249.8  # nm
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 1.518  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 36.75, 1.467369),  # 1
    (0.0, 13.72, 1.418866),
    (-56.047, 74.524, 1.507555),
    (-124.368, 380.874, None),
    (-508.0, -380.874, "mirror"),  # 5
    (-124.368, -74.524, 1.507555),
    (-56.047, -13.72, 1.418866),
    (0.0, -36.75, 1.467369),
    (0.0, -1.518, None),  # 9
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
