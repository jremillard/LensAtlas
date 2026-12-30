"""Zoom lens, 9 elements, 36 to 68 mm, f/3.5 to 5.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d18
    1: (24.11482, 43.862507),
    2: (10.36082, 55.562703),
    3: (0.99892, 70.605759),
}


def rows(d6, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (39.606, 1.5, 1.6968),  # 1
        (16.3986, 8.3, None),
        (-44.2941, 1.1, 1.74442),
        (83.7864, 0.5, None),
        (34.7491, 4.6, 1.62588),  # 5
        (-76.8711, d6, None),
        (20.7417, 4.0, 1.58913),
        (-80.0, 1.0, 1.69895),
        (146.6641, 1.0, None),
        (16.3777, 1.0, 1.7495),  # 10
        (13.1694, 10.50522, None),
        (0.0, 0.5, None),
        (19.8116, 4.0, 1.67162),
        (-188.9723, 1.0, None),
        (-58.2579, 6.0, 1.71736),  # 15
        (17.9096, 1.0, None),
        (34.2637, 4.5, 1.60717),
        (-84.7448, d18, None),  # 18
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
