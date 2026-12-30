"""Magnifying endoscope objective, 9 elements, 1 to 1.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d9, d12
    1: (0.163, 1.274),
    2: (1.299, 0.139),
}


def rows(d9, d12):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (6.88, 0.341, 1.883),  # 1
        (1.121, 0.431, None),
        (0.0, 0.227, 1.699),
        (0.0, 0.158, None),
        (-3.914, 0.265, 1.883),  # 5
        (1.189, 0.732, 1.5174),
        (-2.517, 1.228, None),
        (2.972, 0.46, 1.497),
        (-1.658, d9, None),
        (7.114, 0.598, 1.6727),  # 10
        (-0.841, 0.227, 1.883),
        (5.944, d12, None),
        (2.381, 0.782, 1.5174),
        (-2.607, 0.076, None),
        (12.178, 0.853, 1.4388),  # 15
        (-1.303, 0.303, 1.9229),
        (-3.35, 0.648, None),
        (0.0, 2.422, 1.5592),
        (0.0, 0.227, 1.5163),
        (0.0, 0.0, None),  # 20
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
