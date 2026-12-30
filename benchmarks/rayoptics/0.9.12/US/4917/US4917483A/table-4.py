"""Laser scanning lens, 6 elements, 100 to 70 mm, f/50. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 780.0  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12
    1: (2.35, 147.646057),
    2: (9.35, 115.493401),
}


def rows(d6, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-34.962, 2.94, 1.57),  # 1
        (-19.245, 1.06, None),
        (-19.23, 2.35, 1.73),
        (-28.526, 3.12, None),
        (-18.629, 2.35, 1.73),  # 5
        (-62.423, d6, None),
        (-73.618, 12.94, 1.57),
        (-27.369, 0.59, None),
        (-141.81, 6.47, 1.6),
        (-67.946, 0.29, None),  # 10
        (-554.89, 10.0, 1.6),
        (-97.198, d12, None),  # 12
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
print(json.dumps(out))
