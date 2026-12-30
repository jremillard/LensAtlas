"""Camera lens, 6 elements, 8.23 mm, f/1.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.41  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (7.799, 5.17, 1.52),  # 1
    (40.172, 0.5, None),
    (15.059, 0.8, 1.63251),
    (3.496, 4.46, None),
    (-3.175, 1.39, 1.52),  # 5
    (-3.76, 4.61, None),
    (26.869, 2.5, 1.84666),
    (7.869, 4.67, 1.6871),
    (-11.422, 0.15, None),
    (11.139, 1.84, 1.68869),  # 10
    (73.74, 1.0, None),
    (0.0, 4.0, 1.5168),
    (0.0, 5.719742, None),  # 13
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
