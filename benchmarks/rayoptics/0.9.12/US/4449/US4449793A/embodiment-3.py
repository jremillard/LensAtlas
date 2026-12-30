"""Camera lens, 11 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (222.44, 15.32, 1.5168),  # 1
    (840.03, 0.41, None),
    (122.05, 9.96, 1.6204),
    (54.12, 23.91, None),
    (126.19, 8.16, 1.6204),  # 5
    (55.48, 16.74, None),
    (337.53, 47.12, 1.7552),
    (-348.17, 10.0, None),
    (319.61, 7.85, 1.8052),
    (540.45, 7.5, None),  # 10
    (255.83, 19.33, 1.805),
    (-115.44, 1.02, None),
    (-192.21, 8.19, 1.8052),
    (123.96, 12.0, None),
    (-176.22, 8.6, 1.6968),  # 15
    (-99.87, 12.5, None),
    (-189.34, 4.5, 1.8052),
    (-2018.37, 14.5, 1.7425),
    (-123.63, 0.4, None),
    (483.41, 14.0, 1.6968),  # 20
    (-292.75, 151.235864, None),  # 21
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
