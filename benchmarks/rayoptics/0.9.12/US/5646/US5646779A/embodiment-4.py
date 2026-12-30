"""Camera lens, 13 elements, 276.48 to 293.88 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d16, d26
    1: (1e10, 28.0386, 19.6015, 72.995),
    2: (2200.365, 39.02, 8.6201, 72.995),
}


def rows(d11, d16, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (0.0, 4.0, 1.5168),  # 1
        (0.0, 0.6, None),
        (148.775, 11.0, 1.49782),
        (1291.7928, 0.3, None),
        (142.0522, 15.0, 1.49782),  # 5
        (-376.6713, 6.0, None),
        (-318.971, 5.0, 1.79631),
        (755.2599, 38.0, None),
        (100.0747, 3.5, 1.77279),
        (53.625, 16.0, 1.49782),  # 10
        (-1263.6268, d11, None),
        (-175.4746, 2.7, 1.58913),
        (80.9192, 4.2, None),
        (-173.2581, 7.0, 1.72342),
        (-42.2, 2.8, 1.5168),  # 15
        (73.7941, d16, None),
        (0.0, 2.0, None),
        (191.0046, 5.8, 1.5186),
        (-86.5325, 3.1, None),
        (-42.7962, 4.0, 1.80384),  # 20
        (-63.3964, 7.1, None),
        (-163.9633, 6.7, 1.4645),
        (-51.3067, 6.5, None),
        (0.0, 25.7, None),
        (0.0, 2.0, 1.5168),  # 25
        (0.0, d26, None),  # 26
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
