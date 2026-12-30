"""Projector for a small display inside an operating microscope, by Olympus. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 36.5  # of the object

POSITIONS = {  # d6
    1: (36.5,),
    2: (52.05635,),
}


def rows(d6):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (112.1074, 2.8, 1.816),  # 1
        (-112.1074, 3.1, None),
        (-129.102, 2.2, 1.84666),
        (129.102, 3.1, None),
        (72.0703, 3.2, 1.816),  # 5
        (-72.0703, d6, None),
        (39.0847, 2.2, 1.883),
        (-19.1041, 1.2, None),
        (-12.4648, 1.2, 1.72151),
        (12.4648, 1.2, None),  # 10
        (15.7439, 2.7, 1.883),
        (-25.2987, 8.97, None),
        (0.0, 14.0, 1.56883),
        (0.0, 0.7667, None),  # 14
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
