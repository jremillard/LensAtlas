"""Panorama lens with two mirrors inside glass, for a 1/2" chip, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.071  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (18.2, 2.3, 1.883),  # 1
    (0.0, 4.1, 1.883),
    (13.029, -4.1, "mirror"),
    (-5.0, -4.28, 1.43875),
    (421.0, 4.28, "mirror"),  # 5
    (-5.0, 4.1, 1.883),
    (13.029, 0.0, None),
    (13.029, 0.36, 1.497),
    (4.48, 1.76, 1.78472),
    (-6.9, 0.16, None),  # 10
    (1.621941, 0.74, 1.755),
    (-3.16, 0.44, 1.80809),
    (2.131, 0.071, None),
    (0.0, 1.35, None),
    (-0.804501, 0.48, 1.497),  # 15
    (-1.264, 1.087453, None),
    (0.0, 1.0, 1.5168),
    (0.0, 0.5, None),  # 18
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


out = {}
lens = build(ROWS)
out["image"] = focus(lens)
print(json.dumps(out))
