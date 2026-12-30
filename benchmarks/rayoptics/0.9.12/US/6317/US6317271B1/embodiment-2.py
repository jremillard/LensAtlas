"""Zoom lens, 14 elements, 46 to 88 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d15, d21, d27
    1: (37.696, 6.179, 12.796, 48.283963),
    2: (15.996, 11.109, 7.866, 53.214531),
    3: (1.2, 17.675, 1.3, 59.780883),
}


def rows(d8, d15, d21, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (121.525, 2.686, 1.80518),  # 1
        (317.244, 0.2, None),
        (149.271, 1.5, 1.7725),
        (41.43, 6.599, None),
        (-214.073, 1.5, 1.72916),  # 5
        (92.034, 2.373, None),
        (65.224, 3.479, 1.84666),
        (175.089, d8, None),
        (61.743, 5.814, 1.618),
        (-97.818, 0.2, None),  # 10
        (48.846, 7.087, 1.48749),
        (-58.92, 1.5, 1.80518),
        (103.986, 0.2, None),
        (50.599, 3.109, 1.7725),
        (98.239, d15, None),  # 15
        (0.0, 2.67, None),
        (-58.563, 2.393, 1.80518),
        (-37.393, 1.3, 1.48749),
        (38.721, 3.307, None),
        (-59.64, 1.3, 1.48749),  # 20
        (-323.502, d21, None),
        (108.753, 4.83, 1.7725),
        (-41.802, 0.2, None),
        (116.426, 3.355, 1.6968),
        (-104.348, 1.945, None),  # 25
        (-40.245, 1.5, 1.72825),
        (-453.7, d27, None),  # 27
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
