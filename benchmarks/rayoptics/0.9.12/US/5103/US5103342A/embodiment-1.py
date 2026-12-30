"""Lithography lens, two times smaller, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (43.41538, 6.480122, 1.6935),  # 1
    (308.90689, 0.1, None),
    (34.60635, 5.714502, 1.7003),
    (72.67101, 3.685353, None),
    (143.71997, 2.194718, 1.68893),  # 5
    (23.23475, 7.610805, None),
    (0.0, 3.489249, 1.69895),
    (142.20425, 2.326166, 1.713),
    (0.0, 15.867274, None),
    (-21.81461, 3.333307, 1.6935),  # 10
    (-20.62952, 2.099601, None),
    (-21.07478, 6.774572, 1.68893),
    (-31.14837, 0.183597, None),
    (1984.65, 4.725967, 1.61272),
    (-58.36856, 99.867, None),  # 15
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
