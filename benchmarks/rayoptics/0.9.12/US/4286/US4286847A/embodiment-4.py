"""Camera lens, 8 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (656.0, 12.0, 1.7106),  # 1
    (12987.0, 0.49, None),
    (111.09, 4.5, 1.5111),
    (48.47, 24.0, None),
    (112.17, 4.5, 1.5168),  # 5
    (50.24, 32.58, None),
    (157.13, 40.08, 1.7755),
    (-803.79, 14.5, None),
    (394.63, 8.3, 1.7425),
    (-126.51, 8.01, None),  # 10
    (-235.87, 10.65, 1.8052),
    (125.8, 5.0, None),
    (-250.3, 9.5, 1.6214),
    (-82.3, 0.49, None),
    (1750.7, 7.9, 1.6583),  # 15
    (-160.69, 149.947771, None),  # 16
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
