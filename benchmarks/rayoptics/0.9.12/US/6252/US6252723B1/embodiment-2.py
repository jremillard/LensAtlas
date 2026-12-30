"""Wide-angle lens, 8 elements, 1.59 to 2.65 mm, f/7.1 to 16.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.08  # no value depends on it

POSITIONS = {  # d10, d12, d22
    1: (0.35, 2.07319, 0.003375),
    2: (1.92319, 0.5, 0.036922),
}


def rows(d10, d12, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.4, 1.883),  # 1
        (0.8683, 0.5046, None),
        (0.0, 0.62, 1.51633),
        (0.0, 0.03, None),
        (0.0, 0.4, 1.51633),  # 5
        (0.0, 0.2545, None),
        (1.2262, 0.5702, 1.90135),
        (0.6244, 0.8714, 1.58913),
        (-1.4901, 0.05, None),
        (0.0, d10, None),  # 10
        (-2.1064, 0.35, 1.883),
        (5.4229, d12, None),
        (8.2464, 0.7638, 1.7725),
        (-4.2025, 0.1, None),
        (3.5102, 0.9246, 1.6516),  # 15
        (0.0, 0.4526, None),
        (-4.4938, 0.3, 1.84666),
        (4.9157, 0.7487, 1.54072),
        (-5.4931, 1.951, None),
        (0.0, 2.0, 1.51633),  # 20
        (0.0, 0.7, 1.51633),
        (0.0, d22, None),  # 22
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
