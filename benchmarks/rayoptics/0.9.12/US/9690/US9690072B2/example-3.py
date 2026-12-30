"""Camera lens, 9 elements, 25.01 mm, f/1.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (149.992, 1.48, 1.57501),  # 1
    (19.155, 6.33, None),
    (31.756, 4.34, 1.83481),
    (-48.414, 0.2, None),
    (17.517, 3.08, 1.83481),  # 5
    (32.837, 1.43, None),
    (233.63, 3.55, 1.68893),
    (12.615, 3.0, None),
    (0.0, 3.78, None),
    (-27.147, 3.3, 1.78472),  # 10
    (27.147, 7.61, 1.804),
    (-24.885, 0.2, None),
    (36.657, 3.34, 1.83481),
    (-124.331, 2.5, None),
    (81.208, 1.25, 1.69895),  # 15
    (17.217, 1.27, None),
    (20.924, 3.91, 1.83481),
    (117.559, 10.75, None),
    (0.0, 0.75, 1.51633),
    (0.0, 1.0, None),  # 20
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
