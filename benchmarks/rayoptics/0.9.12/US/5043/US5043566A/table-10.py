"""Laser scanning lens, 6 elements, 151.207 mm, f/6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 860.0  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-63.45, 14.0, 1.80593),  # 1
    (-155.86, 6.83, None),
    (-155.0, 24.75, 1.80593),
    (-96.016, 1.54, None),
    (-487.37, 21.7, 1.80593),  # 5
    (-192.98, 1.5, None),
    (684.351, 20.2, 1.80593),
    (-684.351, 1.5, None),
    (200.0, 22.0, 1.80593),
    (312.4, 24.4, None),  # 10
    (173.534, 30.0, 1.80593),
    (126.66, 24.0, None),
    (0.0, 28.0, 1.79807),
    (0.0, 86.357246, None),  # 14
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
