"""Camera lens for very faint light (living animals, bioluminescence), demagnification 1.25x. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 1.0  # no value depends on it
DISTANCE = 28.73  # of the object

POSITIONS = {  # d32
    1: (10.48456,),
}


def rows(d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (0.0, 6.0, 1.5168),  # 1
        (0.0, 15.45, None),
        (-227.53, 23.34, 1.6511),
        (-62.74, 0.5, None),
        (-193.97, 5.0, 1.7847),  # 5
        (171.2, 0.01, 1.52),
        (171.2, 29.4, 1.6511),
        (-101.28, 5.0, None),
        (193.97, 18.0, 1.651),
        (-976.6, 0.5, None),  # 10
        (87.09, 16.0, 1.6511),
        (389.2, 0.5, None),
        (51.4, 11.22, 1.4875),
        (37.0, 23.44, None),
        (-55.3, 3.5, 1.7847),  # 15
        (56.14, 0.01, 1.52),
        (56.14, 21.0, 1.744),
        (-89.43, 2.0, None),
        (0.0, 4.0, 1.5168),
        (0.0, 2.0, None),  # 20
        (0.0, 4.0, None),
        (0.0, 11.317, None),
        (0.0, 4.52, None),
        (0.0, 1.5, None),
        (166.19, 14.0, 1.744),  # 25
        (-112.47, 0.5, None),
        (45.19, 32.0, 1.744),
        (-62.74, 0.01, 1.52),
        (-62.74, 3.37, 1.7847),
        (50.59, 5.54, None),  # 30
        (0.0, 3.175, 1.4585),
        (0.0, d32, None),  # 32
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
out["image"] = focus(lens)
out["demagnification"] = None  # this program cannot calculate it
print(json.dumps(out))
