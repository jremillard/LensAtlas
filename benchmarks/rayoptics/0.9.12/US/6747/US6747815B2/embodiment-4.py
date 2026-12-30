"""Camera lens, 18 elements, 8.29 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.41  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (42.98, 2.0, 1.8348),  # 1
    (24.65, 5.31, None),
    (107.63, 1.9, 1.804),
    (38.17, 3.03, None),
    (218.66, 1.8, 1.80099),  # 5
    (86.38, 2.23, None),
    (-215.81, 1.8, 1.80609),
    (120.99, 3.8, None),
    (-195.99, 5.33, 1.80439),
    (-33.87, 5.61, None),  # 10
    (-1228.63, 1.7, 1.497),
    (27.92, 11.0, None),
    (175.03, 7.95, 1.54072),
    (-16.07, 1.5, 1.497),
    (-111.25, 28.71, None),  # 15
    (-32.69, 1.44, 1.8348),
    (23.54, 4.81, 1.6668),
    (-35.97, 4.69, None),
    (0.0, 22.67, None),
    (73.81, 7.4, 1.48749),  # 20
    (-44.44, 0.17, None),
    (200.77, 1.3, 1.88299),
    (31.11, 7.6, 1.497),
    (-111.57, 0.95, None),
    (90.56, 1.3, 1.88299),  # 25
    (41.62, 5.75, 1.497),
    (-138.61, 0.12, None),
    (37.26, 6.03, 1.497),
    (-154.08, 5.0, None),
    (0.0, 33.0, 1.60859),  # 30
    (0.0, 13.2, 1.5168),
    (0.0, 4.998123, None),  # 32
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
out["bf_air"] = None  # this program cannot calculate it
print(json.dumps(out))
