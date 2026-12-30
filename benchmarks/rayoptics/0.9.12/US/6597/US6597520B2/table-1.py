"""Panorama lens with two mirrors inside glass, for a 2/3" chip, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.1  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (15.390623, 2.358848, 1.883),  # 1
    (0.0, 4.056893, 1.883),
    (13.481452, -4.056893, "mirror"),
    (-6.072127, -5.822116, 1.43875),
    (309.080513, 5.822116, "mirror"),  # 5
    (-6.072127, 4.056893, 1.883),
    (13.481452, 0.0, None),
    (13.481452, 0.5, 1.497),
    (5.621376, 1.267815, 1.78472),
    (-7.693857, 0.043, None),  # 10
    (1.964969, 1.0, 1.755),
    (-3.523882, 0.39, 1.80809),
    (2.625178, 0.113989, None),
    (0.0, 1.760425, None),
    (-0.986432, 1.06735, 1.497),  # 15
    (-1.741826, 1.524088, None),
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
