"""Camera lens, 5 elements, 1.21 to 1.48 mm, f/6.8 to 9.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.06  # no value depends on it

POSITIONS = {  # d7, d9, d17
    1: (0.1, 1.40581, 0.039658),
    2: (1.35581, 0.15, 0.088882),
}


def rows(d7, d9, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.25, 1.883),  # 1
        (0.7403, 0.4194, None),
        (0.0, 0.2, 1.52287),
        (0.0, 0.05, None),
        (2.1275, 1.7387, 1.68893),  # 5
        (-1.3323, 0.05, None),
        (0.0, d7, None),
        (282.6298, 0.2, 1.84666),
        (2.6319, d9, None),
        (4.5636, 0.8674, 1.883),  # 10
        (-1.756, 0.2, 1.84666),
        (-4.2149, 0.1, None),
        (0.0, 0.62, 1.514),
        (0.0, 1.212, None),
        (0.0, 1.0, 1.51633),  # 15
        (0.0, 0.5, 1.51633),
        (0.0, d17, None),  # 17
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
out["ih_1"] = None  # this program cannot calculate it
print(json.dumps(out))
