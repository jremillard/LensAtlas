"""Camera lens, 10 elements, 55.7 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d11, d22
    1: (1e10, 2.0, 11.246, -0.004106),
    2: (1690.36, 3.321, 9.925, -0.003946),
    3: (360.974, 8.82, 4.426, -0.00315),
}


def rows(d8, d11, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (197.353, 5.47, 1.8042),  # 1
        (-131.514, 0.1, None),
        (38.642, 5.13, 1.6968),
        (101.515, 3.76, None),
        (-84.219, 1.7, 1.76182),  # 5
        (25.468, 0.11, None),
        (25.805, 8.73, 1.85135),
        (-102.73, d8, None),
        (185.666, 4.99, 1.84666),
        (-30.289, 1.2, 1.83481),  # 10
        (27.223, d11, None),
        (0.0, 3.44, None),
        (-25.977, 4.0, 1.72825),
        (26.385, 5.48, 1.883),
        (-34.444, 1.95, None),  # 15
        (45.552, 4.72, 1.83481),
        (-53.119, 1.13, None),
        (-32.934, 1.4, 1.6398),
        (-71583.423, 19.18, None),
        (0.0, 2.8, 1.5168),  # 20
        (0.0, 0.5, None),
        (0.0, d22, None),  # 22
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
