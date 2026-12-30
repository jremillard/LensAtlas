"""Scanner lens, 14 elements, 103.013 mm, magnification -0.8664. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 164.135  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (219.77254, 5.0, 1.49926),  # 1
    (-148.18935, 2.0, 1.518723),
    (1750.9773, 0.2, None),
    (53.00255, 2.0, 1.529262),
    (27.99461, 7.0, 1.595274),  # 5
    (132.47971, 0.2, None),
    (37.69956, 6.3, 1.595274),
    (311.50498, 2.0, 1.516786),
    (18.49513, 5.5, 1.595274),
    (22.01468, 12.5, None),  # 10
    (0.0, 12.4, None),
    (-21.63225, 5.4, 1.529262),
    (-17.30809, 2.1, 1.549827),
    (-186.40078, 6.5, 1.595274),
    (-37.62083, 0.2, None),  # 15
    (-141.20924, 7.0, 1.595274),
    (-28.30091, 2.0, 1.529262),
    (-49.04503, 0.2, None),
    (-1966.1119, 2.0, 1.518723),
    (54.10193, 6.5, 1.49926),  # 20
    (-168.57398, 50.0, None),
    (0.0, 0.8, 1.520327),
    (0.0, 83.04617, None),  # 23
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["m"] = magnification(lens)
print(json.dumps(out))
