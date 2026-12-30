"""Camera finder eyepiece with adjustable focus (-3 to +1 diopters), 3 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (8.1, 0.6),
    2: (5.0, 3.7),
    3: (1.6, 7.1),
}


def rows(d2, d4):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (0.0, 80.0, 1.51633),  # 1
        (0.0, d2, None),
        (-52.31, 1.2, 1.69895),
        (153.41, d4, None),
        (64.01, 3.5, 1.713),  # 5
        (-72.6, 0.2, None),
        (62.88, 2.0, 1.713),
        (161.92, 15.0, None),  # 8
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
radius, thickness, index = table[2]
out["element_2"] = focal_length(build([(radius, thickness, index), (table[3][0], 0.0, None)]))
out["diopters_1"] = None  # this program cannot calculate it
out["diopters_2"] = None  # this program cannot calculate it
out["diopters_3"] = None  # this program cannot calculate it
print(json.dumps(out))
