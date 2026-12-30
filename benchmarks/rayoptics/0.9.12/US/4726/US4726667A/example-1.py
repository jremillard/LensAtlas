"""Zoom lens, 9 elements, 36 to 68.5 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (41.2, 44.560604),
    2: (19.07, 53.686755),
    3: (3.7, 65.744045),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (105.513, 1.98, 1.834),  # 1
        (30.392, 3.96, None),
        (79.779, 1.88, 1.834),
        (34.916, 3.9, None),
        (35.179, 5.05, 1.80518),  # 5
        (110.226, d6, None),
        (69.763, 3.48, 1.7725),
        (-65.479, 1.0, 1.84666),
        (-82.749, 0.1, None),
        (26.956, 3.33, 1.7859),  # 10
        (101.679, 2.04, None),
        (-155.899, 8.16, 1.8061),
        (-72.338, 1.1, 1.78472),
        (21.237, 6.23, None),
        (-159.073, 2.5, 1.56732),  # 15
        (-28.048, d16, None),  # 16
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
print(json.dumps(out))
