"""Endoscope objective, 10 elements, 1 to 1.071 mm, f/9.15 to 12.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d10, d13
    1: (14.613, 0.343, 0.831),
    2: (1.927, 1.003, 0.17),
}


def rows(d10, d13):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.379, 1.88299),  # 1
        (1.314, 0.644, None),
        (0.0, 0.325, 2.001),
        (0.0, 0.206, None),
        (-25.34, 0.65, 1.80264),  # 5
        (-1.509, 0.336, 1.43875),
        (1.041, 1.461, None),
        (2.486, 0.698, 1.497),
        (-1.764, 0.539, None),
        (0.0, d10, None),  # 10
        (-1.753, 0.357, 1.89286),
        (-0.613, 0.271, 2.00069),
        (-2.119, d13, None),
        (-3.502, 0.433, 1.497),
        (-1.502, 0.108, None),  # 15
        (-17.919, 0.606, 1.43875),
        (-1.164, 0.325, 1.94595),
        (-1.895, 1.126, None),
        (0.0, 1.732, 1.88299),
        (0.0, 1.732, 1.88299),  # 20
        (0.0, 0.433, 1.47144),  # 21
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
