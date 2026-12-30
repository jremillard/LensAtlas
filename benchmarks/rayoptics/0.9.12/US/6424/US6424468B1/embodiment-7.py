"""Viewfinder eyepiece for a single-lens reflex camera, 59.8 to 61.4 mm, 3 lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d9, d11
    1: (2.5, 9.5, 18.1),
    2: (4.7, 7.3, 20.0),
    3: (7.4, 4.6, 22.5),
}


def rows(d7, d9, d11):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.2, 1.49108),  # 1
        (0.0, 2.25, None),
        (0.0, 86.518, 1.5168),
        (0.0, 0.5, None),
        (21.136, 7.1, 1.713),  # 5
        (96.945, 8.0, 1.69895),
        (13.33, d7, None),
        (21.554, 5.2, 1.7725),
        (83.401, d9, None),
        (0.0, 1.0, 1.52216),  # 10
        (0.0, d11, None),
        (0.0, 0.0, None),  # 12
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["dioptre_1"] = None  # this program cannot calculate it
out["dioptre_2"] = None  # this program cannot calculate it
out["dioptre_3"] = None  # this program cannot calculate it
print(json.dumps(out))
