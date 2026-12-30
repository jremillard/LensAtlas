"""US7054069B1: projector zoom with room for a prism, 22.8 mm, F/2.35, table 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 19
EPD = 1.0  # no value depends on it
DISTANCE = 868.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (77.9292, 17.0, 1.60993),  # 1
    (261.7451, 1.0, None),
    (87.19324, 12.0, 1.54211),
    (38.92731, 13.13521, None),
    (463.1857, 7.0, 1.55098),  # 5
    (44.84629, 10.88126, None),
    (-88.05297, 8.0, 1.48914),
    (61.84627, 15.91991, None),
    (-67.84419, 8.0, 1.48914),
    (-45.98717, 40.64358, None),  # 10
    (0.0, 7.0, 1.62408),
    (-170.0234, 1.0, None),
    (97.55913, 6.0, 1.81264),
    (403.0285, 39.19208, None),
    (-150.5413, 5.32, 1.48914),  # 15
    (-25.18061, 3.0, 1.62067),
    (-47.42728, 0.3, None),
    (45.29572, 3.0, 1.48914),
    (-116.2633, 1.0, None),
    (151.433, 3.0, 1.62408),  # 20
    (30.75229, 10.86639, None),
    (-19.33477, 4.13, 1.81264),
    (76.59732, 8.2, 1.48914),
    (-28.92318, 0.3, None),
    (251.3355, 8.0, 1.51314),  # 25
    (-37.01035, 1.13545, None),
    (0.0, 5.0, 1.7343),
    (-133.7586, 1.0, None),
    (257.5895, 5.0, 1.76858),
    (-92.83876, 44.193, None),  # 30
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
