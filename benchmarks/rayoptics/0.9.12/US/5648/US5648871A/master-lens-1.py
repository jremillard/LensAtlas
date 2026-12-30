"""Projection lens for film, f = 1, F/5.7, master lens of an anamorphic system. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.2195, 0.0247, 1.81265),  # 1
    (0.5937, 0.0794, 1.51825),
    (-1.4929, 0.0015, None),
    (0.5616, 0.0448, 1.51825),
    (6.6781, 0.0314, None),  # 5
    (4.2353, 0.016, 1.77621),
    (0.4518, 0.0488, None),
    (-0.5076, 0.016, 1.77621),
    (0.3485, 0.0457, 1.85501),
    (6.3524, 0.2932, None),  # 10
    (0.0, 0.0073, None),
    (1.6751, 0.0215, 1.69979),
    (-8.001, 0.0015, None),
    (0.4665, 0.0307, 1.71615),
    (1.3164, 0.0817, None),  # 15
    (-0.7268, 0.1169, 1.73429),
    (0.7269, 0.0191, None),
    (-585.5295, 0.0304, 1.71615),
    (-0.7369, 0.0015, None),
    (1.8553, 0.0377, 1.71615),  # 20
    (-0.9421, 1.330401, None),  # 21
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
