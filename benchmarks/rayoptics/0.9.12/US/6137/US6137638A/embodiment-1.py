"""Zoom projection lens, 12 elements, 34.08 to 42.6 mm, f/2.02 to 2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8, d11, d14
    1: (21.054, 3.534, 9.821, 7.978),
    2: (15.562, 8.162, 13.153, 5.51),
    3: (10.544, 11.016, 17.15, 3.676),
}


def rows(d5, d8, d11, d14):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (77.672, 2.3, 1.58913),  # 1
        (25.66, 7.89, None),
        (-2206.735, 2.5, 1.56732),
        (25.634, 7.4, 1.7859),
        (62.369, d5, None),  # 5
        (75.157, 7.4, 1.8045),
        (-45.376, 2.1, 1.84666),
        (-188.221, d8, None),
        (69.446, 4.3, 1.7725),
        (-145.46, 5.1, None),  # 10
        (0.0, d11, None),
        (-41.536, 2.1, 1.54814),
        (23.255, 3.7, 1.84666),
        (40.319, d14, None),
        (-171.45, 2.3, 1.84666),  # 15
        (31.065, 11.1, 1.58913),
        (-46.39, 0.2, None),
        (111.623, 5.5, 1.62041),
        (-111.623, 0.2, None),
        (50.969, 6.4, 1.62299),  # 20
        (1567.768, 5.0, None),
        (0.0, 30.0, 1.5168),
        (0.0, 6.158, None),  # 23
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
