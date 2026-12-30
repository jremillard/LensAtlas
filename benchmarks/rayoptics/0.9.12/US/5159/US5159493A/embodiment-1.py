"""Photographic lens, 18 elements, 5 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 18
EPD = 0.25  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (113.016, 3.5, 1.7762),  # 1
    (52.644, 12.4, None),
    (133.747, 3.0, 1.82017),
    (52.779, 11.4, None),
    (265.171, 12.2, 1.48914),  # 5
    (-103.514, 0.3, None),
    (93.894, 2.2, 1.85026),
    (48.944, 2.16, None),
    (38.601, 14.7, 1.57561),
    (-147.656, 0.2, None),  # 10
    (46.154, 2.0, 1.88814),
    (18.034, 6.8, None),
    (85.695, 6.7, 1.85501),
    (-28.235, 2.0, 1.82548),
    (27.853, 43.56, None),  # 15
    (-88.664, 2.0, 1.73233),
    (17.089, 6.3, 1.7231),
    (-85.172, 12.5, None),
    (538.373, 3.5, 1.88814),
    (22.73, 8.7, 1.51976),  # 20
    (-39.609, 0.3, None),
    (-388.202, 6.8, 1.49845),
    (-19.124, 2.5, 1.85649),
    (-43.72, 0.3, None),
    (-2222.3, 2.5, 1.85649),  # 25
    (91.358, 5.8, 1.49845),
    (-64.337, 2.2, None),
    (-194.823, 7.1, 1.48915),
    (-29.043, 0.3, None),
    (70.108, 7.1, 1.71615),  # 30
    (-257.887, 2.0, None),
    (0.0, 33.0, 1.58566),
    (0.0, 13.2, 1.51872),
    (0.0, 7.149388, None),  # 34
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
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 31, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[30:-1])
print(json.dumps(out))
