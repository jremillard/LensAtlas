"""Scanner lens, 13 elements, 97.015 mm, magnification -0.8664. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 161.8772  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (114.35514, 6.8, 1.49926),  # 1
    (-56.53694, 1.9, 1.518723),
    (378.20327, 0.1, None),
    (51.04294, 1.9, 1.529262),
    (25.33426, 7.4, 1.595274),  # 5
    (139.39757, 0.1, None),
    (37.22778, 5.8, 1.595274),
    (310.91251, 1.9, 1.516786),
    (17.6805, 5.1, 1.615215),
    (21.11253, 12.0, None),  # 10
    (0.0, 11.0, None),
    (-20.1724, 7.1, 1.529262),
    (-129.29627, 6.1, 1.595274),
    (-35.61189, 0.1, None),
    (-180.6142, 6.4, 1.595274),  # 15
    (-31.31239, 1.9, 1.529262),
    (-49.98169, 0.1, None),
    (-238.02781, 1.9, 1.518723),
    (101.5661, 5.1, 1.49926),
    (-137.43913, 50.0, None),  # 20
    (0.0, 0.8, 1.520327),
    (0.0, 69.6238, None),  # 22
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
