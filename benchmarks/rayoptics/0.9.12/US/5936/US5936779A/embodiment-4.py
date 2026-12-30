"""Camera lens, 11 elements, 45.1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (57.4322, 4.97, 1.71615),  # 1
    (-208.711, 0.651, None),
    (22.1251, 3.355, 1.48915),
    (14.6316, 6.348, None),
    (-33.8819, 2.0, 1.67158),  # 5
    (37.0659, 1.962, None),
    (-260.6315, 6.548, 1.48915),
    (26.8439, 3.5, 1.85504),
    (-244.0879, 2.01, None),
    (0.0, 3.443, None),  # 10
    (-48.2322, 5.0, 1.48915),
    (-15.8482, 2.294, 1.63004),
    (-29.9018, 15.654, None),
    (-76.5997, 3.65, 1.80642),
    (42.2078, 6.907, 1.48915),  # 15
    (-43.2021, 8.936, None),
    (108.075, 8.821, 1.49845),
    (-43.6766, 2.0, None),
    (76.2644, 4.0, 1.48915),
    (1917.4776, 1.701, None),  # 20
    (0.0, 2.0, 1.51825),
    (0.0, 2.0, None),
    (0.0, 18.0, 1.51825),
    (0.0, 4.0, None),
    (0.0, 55.0, 1.58566),  # 25
    (0.0, 1.0, None),
    (0.0, 10.0, 1.51825),
    (0.0, 1.240582, None),  # 28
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
