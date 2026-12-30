"""Super-8 zoom lens with afocal front part, 11 elements, 0.575 to 1.8 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.029  # no value depends on it

POSITIONS = {  # d6, d11, d21
    1: (0.0425, 0.9564, 0.59),
    2: (0.6174, 0.6338, 0.59),
    3: (0.9417, 0.0645, 0.59),
}


def rows(d6, d11, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (5.308, 0.08, 1.805),  # 1
        (1.75, 0.07, None),
        (2.104, 0.28, 1.603),
        (-25.054, 0.01, None),
        (1.66, 0.28, 1.658),  # 5
        (-30.293, d6, None),
        (7.378, 0.06, 1.658),
        (0.648, 0.14, None),
        (-1.31, 0.06, 1.67),
        (0.8, 0.14, 1.805),  # 10
        (23.022, d11, None),
        (1.767, 0.1, 1.689),
        (-17.389, 0.5, None),
        (0.544, 0.18, 1.713),
        (-5.043, 0.11, None),  # 15
        (-0.985, 0.2, 1.785),
        (0.474, 0.2, None),
        (-2.559, 0.12, 1.641),
        (-0.744, 0.01, None),
        (0.69, 0.17, 1.641),  # 20
        (-4.02, d21, None),  # 21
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
