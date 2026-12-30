"""Camera lens for very faint light (living animals, bioluminescence), demagnification 5x. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it
DISTANCE = 231.79  # of the object

POSITIONS = {  # d26
    1: (10.37166,),
}


def rows(d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (0.0, 6.0, 1.5168),  # 1
        (0.0, 73.7, None),
        (193.97, 18.0, 1.651),
        (-976.6, 0.5, None),
        (87.09, 16.0, 1.6511),  # 5
        (389.2, 0.5, None),
        (51.4, 11.22, 1.4875),
        (37.0, 23.44, None),
        (-55.3, 3.5, 1.7847),
        (56.14, 0.01, 1.52),  # 10
        (56.14, 21.0, 1.744),
        (-89.43, 2.0, None),
        (0.0, 4.0, 1.5168),
        (0.0, 2.0, None),
        (0.0, 4.0, None),  # 15
        (0.0, 11.317, None),
        (0.0, 4.52, None),
        (0.0, 1.5, None),
        (166.19, 14.0, 1.744),
        (-112.47, 0.5, None),  # 20
        (45.19, 32.0, 1.744),
        (-62.74, 0.01, 1.52),
        (-62.74, 3.37, 1.7847),
        (50.59, 5.54, None),
        (0.0, 3.175, 1.4585),  # 25
        (0.0, d26, None),  # 26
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
