"""Zoom lens, 12 elements, 36.299 to 77.89 mm, f/3.69 to 6.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d17, d23
    1: (3.3902, 1.6192, 14.6856, 6.198847),
    2: (7.6939, 3.0534, 9.1012, 18.074943),
    3: (13.7691, 5.0785, 4.4111, 30.292256),
}


def rows(d6, d11, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (-140.041, 1.5, 1.80384),  # 1
        (28.595, 1.0, None),
        (29.422, 5.3, 1.62041),
        (-43.637, 0.1, None),
        (23.362, 2.6, 1.62041),  # 5
        (43.413, d6, None),
        (-22.611, 1.1, 1.80411),
        (14.355, 3.1, 1.74077),
        (-57.808, 0.8, None),
        (-160.21, 2.0, 1.5186),  # 10
        (-19.004, d11, None),
        (0.0, 2.0, None),
        (-14.37, 5.7, 1.5186),
        (-9.069, 1.4, 1.86074),
        (-13.774, 0.1, None),  # 15
        (70.726, 2.7, 1.5186),
        (-26.349, d17, None),
        (-31.599, 3.4, 1.79504),
        (-18.398, 2.2, None),
        (-17.49, 1.3, 1.84042),  # 20
        (-90.003, 4.0, None),
        (-19.905, 1.4, 1.713),
        (-54.4, d23, None),  # 23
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
