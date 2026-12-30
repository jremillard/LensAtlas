"""Color-corrected copying lens (apochromat), 6 elements, 100 mm, f/8, magnification 1, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 178.393  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (35.105, 4.66, 1.8044),  # 1
    (-81.831, 0.18, None),
    (-76.521, 1.5, 1.72047),
    (20.33, 0.27, None),
    (22.234, 2.64, 1.863),  # 5
    (37.249, 22.2, None),
    (-37.249, 2.64, 1.863),
    (-22.234, 0.27, None),
    (-20.33, 1.5, 1.72047),
    (76.521, 0.18, None),  # 10
    (81.831, 4.66, 1.8044),
    (-35.105, 178.3923, None),  # 12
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
