"""Micro film lens for 365 nm, 1/10, NA 0.30, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.0  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-1.6918, 0.3359, 1.50405),  # 1
    (-2.5058, 0.1679, 1.67357),
    (7.4793, 1.3684, None),
    (34.4297, 0.2749, 1.64083),
    (-2.9883, 0.0084, None),  # 5
    (2.5689, 0.3594, 1.64083),
    (-13.5736, 0.0041, None),
    (1.2594, 0.2603, 1.64083),
    (2.4748, 0.0041, None),
    (0.9243, 0.2314, 1.64083),  # 10
    (1.1089, 0.0041, None),
    (0.7576, 0.2939, 1.58016),
    (4.9475, 0.1259, 1.67357),
    (0.3169, 0.3421, None),
    (-0.8299, 0.1446, 1.67357),  # 15
    (-2.0211, 0.033, None),
    (-2.4178, 0.0715, 1.5493),
    (0.43, 0.1572, 1.66596),
    (-0.8009, 0.0278, None),
    (0.4379, 0.2079, 1.50405),  # 20
    (0.8048, 0.06503975, None),  # 21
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
