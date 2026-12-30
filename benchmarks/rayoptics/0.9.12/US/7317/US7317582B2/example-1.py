"""Zoom projection lens, 16 elements, 37.08 to 55.57 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d33, d35
    1: (2.0, 30.0, 19.38, -0.5643623),
    2: (25.97, 2.0, 28.0, -0.3233888),
}


def rows(d4, d14, d33, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (106.344, 3.4, 1.78472),  # 1
        (72.165, 0.8, None),
        (76.842, 11.3, 1.62299),
        (1533.061, d4, None),
        (160.815, 4.8, 1.7725),  # 5
        (2545.794, 0.8, None),
        (114.985, 2.5, 1.497),
        (26.964, 10.8, None),
        (-197.147, 2.1, 1.497),
        (35.249, 1.6, None),  # 10
        (34.148, 6.2, 1.7495),
        (83.884, 5.8, None),
        (-40.964, 2.0, 1.8042),
        (-66.146, d14, None),
        (195.658, 2.0, 1.883),  # 15
        (54.286, 14.2, None),
        (115.173, 4.0, 1.5927),
        (-132.468, 0.0, None),
        (0.0, 33.7, None),
        (192.792, 7.5, 1.497),  # 20
        (-91.057, 0.6, None),
        (44.779, 8.9, 1.497),
        (189.368, 0.4, None),
        (225.543, 2.6, 1.8042),
        (50.71, 14.2, None),  # 25
        (179.268, 4.7, 1.7725),
        (59.193, 1.9, None),
        (83.147, 12.0, 1.4565),
        (-51.009, 2.5, None),
        (-45.165, 3.5, 1.834),  # 30
        (-63.789, 0.3, None),
        (77.189, 12.2, 1.4565),
        (-90.597, d33, None),
        (0.0, 88.0, 1.5168),
        (0.0, d35, None),  # 35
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
print(json.dumps(out))
