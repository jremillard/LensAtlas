"""Color-corrected copying lens (apochromat), 6 elements, 100 mm, f/7.5, magnification 1, f/7.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 186.612  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (23.998, 4.45, 1.7),  # 1
    (-124.758, 0.27, None),
    (-116.169, 1.6, 1.65412),
    (18.67, 0.77, None),
    (26.639, 2.74, 1.72),  # 5
    (38.117, 8.4, None),
    (-38.117, 2.74, 1.72),
    (-26.639, 0.77, None),
    (-18.67, 1.6, 1.65412),
    (116.169, 0.27, None),  # 10
    (124.758, 4.45, 1.7),
    (-23.998, 186.613, None),  # 12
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
