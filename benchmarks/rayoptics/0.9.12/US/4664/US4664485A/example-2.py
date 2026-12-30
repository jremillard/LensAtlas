"""Camera finder eyepiece with adjustable focus (-3 to +1 diopters), 4 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d10
    1: (6.9, 0.5),
    2: (3.8, 3.6),
    3: (0.5, 6.9),
}


def rows(d8, d10):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.5, 1.49171),  # 1
        (0.0, 0.1, None),
        (0.0, 6.4, 1.65844),
        (-66.41, 1.6, None),
        (0.0, 81.04, 1.51633),  # 5
        (0.0, 1.6, None),
        (224.15, 1.2, 1.76182),
        (33.98, d8, None),
        (33.92, 3.3, 1.60311),
        (1230.93, d10, None),  # 10
        (81.2, 2.5, 1.51633),
        (-98.23, 15.0, None),  # 12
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
radius, thickness, index = table[4]
out["element_3"] = focal_length(build([(radius, thickness, index), (table[5][0], 0.0, None)]))
radius, thickness, index = table[6]
out["element_4"] = focal_length(build([(radius, thickness, index), (table[7][0], 0.0, None)]))
out["diopters_1"] = None  # this program cannot calculate it
out["diopters_2"] = None  # this program cannot calculate it
out["diopters_3"] = None  # this program cannot calculate it
print(json.dumps(out))
