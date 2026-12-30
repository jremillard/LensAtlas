"""Zoom lens, 13 elements, 7.5 to 45 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 0.39  # no value depends on it

POSITIONS = {  # d5, d10, d12, d24
    1: (0.47, 20.9, 2.88, 16.2567),
    2: (21.42, 1.88, 0.95, 16.27639),
}


def rows(d5, d10, d12, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (131.24, 1.1, 1.7618),  # 1
        (35.17, 7.3, 1.6775),
        (-171.29, 0.1, None),
        (28.07, 4.3, 1.6583),
        (81.65, d5, None),  # 5
        (38.42, 0.8, 1.6935),
        (11.43, 4.23, None),
        (-26.48, 0.8, 1.6583),
        (13.1, 2.7, 1.8052),
        (59.12, d10, None),  # 10
        (-9.51, 0.8, 1.6935),
        (-92.19, d12, None),
        (-50.96, 1.6, 1.6775),
        (-15.46, 0.1, None),
        (35.6, 1.45, 1.6775),  # 15
        (-55.42, 13.2, None),
        (17.05, 2.02, 1.6968),
        (-843.0, 2.22, None),
        (-24.75, 0.94, 1.7618),
        (18.32, 1.54, None),  # 20
        (77.57, 2.66, 1.6214),
        (-20.07, 0.22, None),
        (17.83, 2.4, 1.6214),
        (-123.72, d24, None),  # 24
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
