"""Projector for a small display inside an operating microscope, by Olympus. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 36.5711  # of the object

POSITIONS = {  # d7
    1: (6.0,),
    2: (21.5536,),
}


def rows(d7):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (85.0398, 2.1, 1.76182),  # 1
        (29.4024, 4.5, 1.51633),
        (-40.1071, 2.0, None),
        (492.0841, 2.5, 1.51742),
        (-51.2531, 15.0, None),  # 5
        (0.0, 12.0, 1.56883),
        (0.0, d7, None),
        (0.0, 11.0, 1.56883),
        (0.0, 2.4, None),
        (14.2721, 4.0, 1.51742),  # 10
        (-8.0096, 1.1, 1.76182),
        (-16.512, 8.5, None),
        (0.0, 14.0, 1.56883),
        (0.0, 0.5, None),  # 14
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
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["image_2"] = focus(lens)
print(json.dumps(out))
