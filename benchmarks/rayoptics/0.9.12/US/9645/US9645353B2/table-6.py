"""Camera lens, 13 elements, 82.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (67.7293, 6.148, 2.001),  # 1
    (388.3279, 0.94, None),
    (52.3968, 6.694, 1.497),
    (-1410.329, 1.5, 1.834),
    (90.6135, 3.18, None),  # 5
    (713.799, 1.48, 1.73985),
    (39.3695, 8.385, None),
    (38.9587, 4.93, 1.881),
    (114.7385, 0.2, None),
    (48.0249, 1.28, 1.71736),  # 10
    (23.1269, 7.56, 1.497),
    (-1336.7107, 1.628, None),
    (245.1992, 1.18, 1.61293),
    (26.1768, 5.15, None),
    (0.0, 4.15, None),  # 15
    (71.2071, 2.66, 1.78066),
    (-1862.3061, 0.54, None),
    (1476.2696, 0.84, 1.62004),
    (63.6204, 5.477, None),
    (-26.3232, 1.0, 1.71736),  # 20
    (88.4941, 7.233, 1.91082),
    (-38.0813, 0.2, None),
    (654.2754, 4.43, 2.001),
    (-87.5721, 41.568, None),
    (0.0, 2.0, 1.5168),  # 25
    (0.0, 1.0, None),  # 26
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
