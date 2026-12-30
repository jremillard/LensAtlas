"""Zoom lens, 13 elements, 131.5 to 51.5 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d14, d23
    1: (34.6, 4.2, 2.5, 45.004777),
    2: (1.0, 30.73, 9.57, 45.021532),
}


def rows(d5, d11, d14, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (85.57, 1.7, 1.8052),  # 1
        (46.5, 5.9, 1.67),
        (144.18, 0.1, None),
        (69.13, 4.6, 1.6783),
        (508.1, d5, None),  # 5
        (-696.6, 1.3, 1.6968),
        (22.62, 4.6, None),
        (-276.75, 1.2, 1.6583),
        (72.07, 0.5, None),
        (32.88, 3.0, 1.8052),  # 10
        (103.59, d11, None),
        (-43.85, 1.0, 1.6783),
        (-161.29, 1.5, 1.683),
        (-105.49, d14, None),
        (88.54, 3.7, 1.6405),  # 15
        (-53.51, 0.1, None),
        (37.18, 6.0, 1.5168),
        (-44.76, 2.0, 1.8074),
        (222.8, 27.15, None),
        (217.8, 3.5, 1.5168),  # 20
        (-46.41, 8.4, None),
        (-23.57, 2.0, 1.5714),
        (-55.25, d23, None),  # 23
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
