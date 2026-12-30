"""Zoom lens, 18 elements, 150 to 600 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d19, d24, d32
    1: (0.613, 42.983, 114.768, 123.4562),
    2: (98.824, 30.679, 28.861, 123.4571),
    3: (148.633, 6.201, 3.53, 123.4538),
}


def rows(d14, d19, d24, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (406.814, 9.0, 1.48749),  # 1
        (-551.407, 0.2, None),
        (143.477, 7.7, 1.497),
        (411.038, 31.3, None),
        (1242.6, 3.5, 1.7859),  # 5
        (218.21, 6.02, None),
        (415.61, 3.5, 1.7859),
        (182.256, 37.2, None),
        (337.9, 5.8, 1.497),
        (-584.48, 0.2, None),  # 10
        (152.625, 5.5, 1.497),
        (509.52, 2.0, None),
        (540.33, 3.0, 1.60311),
        (301.78, d14, None),
        (-928.402, 1.5, 1.6968),  # 15
        (67.2, 6.48, None),
        (-68.245, 1.5, 1.6968),
        (64.844, 3.58, 1.80518),
        (-3589.0, d19, None),
        (705.266, 3.83, 1.60311),  # 20
        (-76.8, 0.2, None),
        (131.558, 4.53, 1.48749),
        (-84.424, 1.5, 1.834),
        (-2030.0, d24, None),
        (199.89, 4.0, 1.60311),  # 25
        (-377.69, 0.42, None),
        (49.759, 5.72, 1.497),
        (-236.28, 2.0, 1.59551),
        (74.642, 47.99, None),
        (-85.727, 1.5, 1.804),  # 30
        (41.137, 8.23, 1.59551),
        (-53.983, d32, None),  # 32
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
