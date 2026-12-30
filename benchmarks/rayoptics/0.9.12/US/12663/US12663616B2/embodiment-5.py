"""Camera lens, 6 elements, 9.284 mm, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 4
EPD = 0.46  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-11.154, 1.0, 1.5168),  # 1
    (8.606, 3.414, None),
    (15.6, 1.56, 1.8467),
    (-19.46, 0.078, None),
    (5.575, 2.833, 1.618),  # 5
    (-7.362, 0.0, None),
    (-7.965, 0.6, 1.8467),
    (4.678, 0.684, None),
    (-7.264, 1.073, 1.804),
    (-7.264, 0.1, None),  # 10
    (9.753, 4.94, 1.804),
    (-25.715, 2.944, None),
    (0.0, 0.3, 1.5168),
    (0.0, 5.045, None),
    (0.0, 0.4, 1.5168),  # 15
    (0.0, 0.2, None),  # 16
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
