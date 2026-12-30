"""Camera finder eyepiece with adjustable focus, 4 elements, 66.34 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (3.639, 0.307),
    2: (2.873, 1.073),
    3: (0.615, 3.331),
}


def rows(d4, d8):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (140.0, 79.611, 1.51633),  # 1
        (0.0, 1.5, None),
        (-112.6511, 1.275, 1.72825),
        (38.3329, d4, None),
        (64.3068, 2.774, 1.617),  # 5
        (-238.3142, 0.345, None),
        (34.9388, 2.314, 1.7725),
        (-293.4015, d8, None),
        (0.0, 0.848, 1.51633),
        (0.0, 18.0, None),  # 10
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["diopters_1"] = None  # this program cannot calculate it
out["diopters_2"] = None  # this program cannot calculate it
out["diopters_3"] = None  # this program cannot calculate it
print(json.dumps(out))
