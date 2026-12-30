"""Camera lens, 8 elements, 12.3 mm, f/0.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.62  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (21.238, 6.1, 1.834),  # 1
    (-671.565, 0.39, None),
    (60.867, 1.9, 1.51762),
    (38.279, 1.38, None),
    (-531.905, 1.5, 1.5),  # 5
    (8.193, 5.54, None),
    (-7.297, 2.27, 1.84666),
    (-11.221, 3.18, None),
    (-80.165, 4.46, 1.84666),
    (18.391, 7.55, 1.77249),  # 10
    (-20.71, 0.1, None),
    (27.669, 5.64, 1.51634),
    (-40.774, 0.22, None),
    (15.717, 5.86, 1.7725),
    (44.354, 5.92, None),  # 15
    (0.0, 6.0, 1.49782),
    (0.0, 0.003717, None),  # 17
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
