"""Zoom lens, 15 elements, 100 to 400 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d14, d17, d26
    1: (2.19, 79.29, 10.98, 65.301562),
    2: (43.59, 3.34, 45.53, 65.337708),
}


def rows(d9, d14, d17, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (129.904, 6.6, 1.48749),  # 1
        (318.452, 0.8, None),
        (71.844, 9.6, 1.48749),
        (214.556, 0.8, None),
        (84.735, 3.8, 1.68893),  # 5
        (54.895, 19.82, None),
        (95.033, 10.9, 1.48749),
        (-116.643, 3.3, 1.60342),
        (-500.224, d9, None),
        (-474.527, 1.8, 1.7725),  # 10
        (51.878, 4.0, None),
        (-53.307, 2.0, 1.6968),
        (55.43, 4.2, 1.84666),
        (-453.287, d14, None),
        (102.639, 6.1, 1.48749),  # 15
        (-41.72, 2.2, 1.72047),
        (-77.12, d17, None),
        (51.93, 4.4, 1.48749),
        (510.371, 2.2, 1.76182),
        (161.105, 63.53, None),  # 20
        (74.719, 3.2, 1.60342),
        (351.079, 4.38, None),
        (-38.483, 1.8, 1.7725),
        (95.009, 0.2, None),
        (72.034, 5.6, 1.53172),  # 25
        (-53.11, d26, None),  # 26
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
