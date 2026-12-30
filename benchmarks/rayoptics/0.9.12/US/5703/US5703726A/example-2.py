"""Camera lens, 5 elements, 6.84 mm, f/2.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.34  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (15.54, 1.5, 1.728),  # 1
    (6.83, 10.29, None),
    (-13.56, 3.68, 1.728),
    (-10.18, 11.09, None),
    (0.0, 1.74, None),  # 5
    (5.75, 2.6, 1.728),
    (-19.53, 0.57, None),
    (-8.5, 1.5, 1.72595),
    (5.02, 0.6, None),
    (16.14, 1.86, 1.64673),  # 10
    (-7.6, 1.05, None),
    (0.0, 3.56, 1.5443),
    (0.0, 3.0, None),
    (0.0, 0.76, 1.53338),
    (0.0, 1.32, None),  # 15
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
