"""Projection lens, 9 elements, 59.661 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 859.8965  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (145.383, 9.0, 1.51825),  # 1
    (1845.534, 0.2, None),
    (93.695, 3.0, 1.59143),
    (47.121, 14.7, None),
    (113.826, 3.0, 1.6966),  # 5
    (47.82, 45.0, None),
    (256.091, 2.0, 1.6966),
    (23.674, 7.5, 1.62408),
    (259.917, 64.17, None),
    (-159.699, 2.0, 1.79192),  # 10
    (165.767, 7.6, 1.51825),
    (-75.809, 0.3, None),
    (-285.46, 6.7, 1.48915),
    (-98.567, 0.2, None),
    (281.125, 8.5, 1.51825),  # 15
    (-91.824, 170.3196, None),  # 16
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
