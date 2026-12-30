"""Camera lens, 9 elements, 25 mm, f/1.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (150.0, 1.4, 1.60342),  # 1
    (17.575, 5.62, None),
    (26.712, 4.39, 1.83481),
    (-47.19, 0.2, None),
    (16.624, 4.21, 1.834),  # 5
    (26.327, 1.58, None),
    (992.053, 1.0, 1.69895),
    (12.801, 3.0, None),
    (0.0, 5.51, None),
    (-26.208, 1.2, 1.69895),  # 10
    (21.482, 6.22, 1.59522),
    (-22.079, 0.2, None),
    (38.009, 4.0, 1.788),
    (-48.372, 3.3, None),
    (34.135, 1.59, 1.60342),  # 15
    (14.848, 0.69, None),
    (18.204, 3.26, 1.788),
    (42.236, 10.87, None),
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
