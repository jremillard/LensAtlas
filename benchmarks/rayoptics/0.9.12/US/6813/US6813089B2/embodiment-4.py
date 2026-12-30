"""Television camera extender 1.5x, 7 elements with 2 glass blocks, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it
DISTANCE = -40.0266  # of the object

POSITIONS = {  # d16
    1: (10.43717,),
}


def rows(d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (0.0, 3.3, None),  # 1
        (69.477, 2.0, 1.88299),
        (29.995, 4.08, None),
        (139.669, 2.0, 1.88299),
        (19.793, 5.91, 1.80517),  # 5
        (195.899, 6.77, None),
        (-40.425, 1.5, 1.834),
        (200.508, 7.87, None),
        (136.576, 5.04, 1.788),
        (-69.407, 0.2, None),  # 10
        (38.415, 10.36, 1.48749),
        (-49.943, 2.0, 1.80809),
        (-96.262, 0.0, None),
        (0.0, 33.0, 1.58266),
        (0.0, 13.2, 1.51632),  # 15
        (0.0, d16, None),  # 16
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["m"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
