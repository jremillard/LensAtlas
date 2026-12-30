"""Reproduction lens, 10 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.0  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.6944, 0.2531, 1.65306),  # 1
    (-7.995, 0.0027, None),
    (0.9213, 0.2268, 1.75176),
    (1.5006, 0.0757, None),
    (12.8265, 0.1209, 1.52619),  # 5
    (0.4699, 0.2956, None),
    (-0.4592, 0.0947, 1.80878),
    (4.9587, 0.3022, 1.65306),
    (-0.7641, 0.0039, None),
    (2.6951, 0.0757, 1.69992),  # 10
    (0.9254, 0.3022, 1.65306),
    (-1.2079, 0.0037, None),
    (1.8887, 0.1588, 1.65306),
    (-299.8532, 0.0259, None),
    (0.9668, 0.189, 1.75376),  # 15
    (0.5543, 0.432, 1.65306),
    (1.3012, 0.317679, None),  # 17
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
