"""Projection television lens with gap for a mirror, 24 mm F/4.5, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (138.07949, 8.9, 1.6998),  # 1
    (1129.63736, 0.1, None),
    (117.39695, 2.01, 1.61686),
    (32.01591, 11.58, None),
    (165.64017, 2.01, 1.64129),  # 5
    (36.43719, 68.93, None),
    (145.52849, 4.1, 1.81264),
    (-115.3088, 48.14, None),
    (-101.53291, 2.57, 1.81264),
    (41.07525, 13.71, 1.73234),  # 10
    (-70.47261, 0.1, None),
    (142.18918, 4.96, 1.6998),
    (-440.96858, 0.1, None),
    (79.84551, 7.84, 1.6998),
    (259.5719, 5.0, None),  # 15
    (0.0, 51.0, 1.51872),
    (0.0, 10.91653, None),  # 17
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
