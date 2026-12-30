"""Camera lens, 10 elements, 1 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.0  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (5.448, 0.354, 1.4745),  # 1
    (1.362, 0.774, None),
    (-67.69, 0.283, 1.4745),
    (1.499, 0.496, None),
    (-4.428, 0.701, 1.4745),  # 5
    (-2.219, 0.625, None),
    (6.153, 0.481, 1.4745),
    (-2.065, 1.293, None),
    (-1.476, 0.142, 1.4745),
    (-7.337, 0.115, None),  # 10
    (2.745, 0.608, 1.4449),
    (-0.948, 0.038, None),
    (-0.834, 0.156, 1.4745),
    (1.524, 0.068, None),
    (4.915, 0.495, 1.4449),  # 15
    (-1.248, 0.014, None),
    (2.308, 0.531, 1.4449),
    (-1.195, 0.15, None),
    (-1.173, 0.142, 1.4745),
    (-2.432, 0.2, None),  # 20
    (0.0, 0.1, 1.4745),
    (0.0, 1.273404, None),  # 22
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
