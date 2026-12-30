"""Camera lens, 12 elements, 283.42 to 293.99 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d14, d24
    1: (1e10, 25.9474, 22.08, 83.631),
    2: (2208.764, 42.4151, 5.6123, 83.631),
}


def rows(d9, d14, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (113.0615, 15.0, 1.49782),  # 1
        (-4171.0168, 1.14, None),
        (143.5217, 14.0, 1.435),
        (-1026.4512, 8.566, None),
        (-470.7706, 5.899, 1.7495),  # 5
        (385.2294, 29.084, None),
        (85.534, 2.761, 1.6516),
        (40.4354, 15.0, 1.49782),
        (139.9153, d9, None),
        (-551.4153, 7.0, 1.72342),  # 10
        (-62.9412, 2.243, 1.5186),
        (111.4623, 5.0, None),
        (-110.3623, 2.243, 1.53996),
        (71.9391, d14, None),
        (0.0, 3.0, None),  # 15
        (407.5412, 6.2, 1.49782),
        (-89.3797, 3.5, None),
        (-39.8769, 5.8, 1.80411),
        (-56.4673, 5.042, None),
        (-766.2726, 6.0, 1.49782),  # 20
        (-58.0553, 15.2, None),
        (0.0, 4.9, None),
        (0.0, 2.0, 1.5168),
        (0.0, d24, None),  # 24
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
