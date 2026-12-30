"""Scanner lens, 14 elements, 99.804 mm, magnification -0.8664. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 155.075  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (54.611, 5.4, 1.49926),  # 1
    (-349.981, 1.9, 1.518723),
    (147.015, 0.2, None),
    (64.455, 1.9, 1.529262),
    (27.256, 6.0, 1.595274),  # 5
    (104.65, 0.3, None),
    (36.883, 5.2, 1.595274),
    (143.239, 1.9, 1.516786),
    (16.6502, 5.2, 1.615215),
    (20.7999, 12.2, None),  # 10
    (0.0, 11.7, None),
    (-19.3005, 5.1, 1.529262),
    (-17.0002, 2.0, 1.516786),
    (-98.205, 5.1, 1.595274),
    (-33.123, 0.3, None),  # 15
    (-121.029, 7.1, 1.595274),
    (-26.53, 1.9, 1.529262),
    (-77.998, 0.3, None),
    (-399.919, 1.9, 1.518723),
    (89.173, 7.2, 1.49926),  # 20
    (-59.701, 100.0, None),
    (0.0, 0.8, 1.520327),
    (0.0, 26.85928, None),  # 23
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
