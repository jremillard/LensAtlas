"""Wide-angle lens, 9 elements, 1.49 to 2.94 mm, f/6.7 to 17.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.074  # no value depends on it

POSITIONS = {  # d12, d14, d24
    1: (0.35, 2.54649, -0.048049),
    2: (2.39649, 0.5, 0.027224),
}


def rows(d12, d14, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.4, 1.883),  # 1
        (0.9925, 0.6239, None),
        (0.0, 0.62, 1.51633),
        (0.0, 0.03, None),
        (0.0, 0.4, 1.51633),  # 5
        (0.0, 0.2, None),
        (0.0, 0.3, 1.84666),
        (2.252, 0.7, 1.51742),
        (-2.252, 0.05, None),
        (4.0594, 1.0635, 1.60342),  # 10
        (-2.5841, 0.05, None),
        (0.0, d12, None),
        (-3.5618, 0.35, 1.883),
        (3.5618, d14, None),
        (-42.9033, 0.742, 1.72916),  # 15
        (-3.9283, 0.05, None),
        (3.9283, 0.742, 1.72916),
        (42.9033, 0.5016, None),
        (-6.1532, 0.3, 1.84666),
        (6.1532, 0.866, 1.741),  # 20
        (-9.199, 3.9444, None),
        (0.0, 2.8, 1.51633),
        (0.0, 0.7, 1.51633),
        (0.0, d24, None),  # 24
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
out["ih_2"] = None  # this program cannot calculate it
print(json.dumps(out))
