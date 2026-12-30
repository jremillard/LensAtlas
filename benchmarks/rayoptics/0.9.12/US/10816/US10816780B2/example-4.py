"""Fisheye projection lens with an image inside, 23 elements, 9 mm, f/2.5 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 35
EPD = 0.45  # no value depends on it

POSITIONS = {  # d14, d18, d49
    1: (1.9947, 6.2449, 9.39214),
    2: (2.0, 6.2396, 9.41206),
    3: (1.9927, 6.2468, 9.38354),
}


def rows(d14, d18, d49):
    """Surfaces 1 to 49: radius (0 is flat), thickness, index."""
    return [
        (63.6507, 3.5, 1.8042),  # 1
        (32.0063, 7.6599, None),
        (58.1177, 2.5, 1.8042),
        (20.043, 9.9798, None),
        (-16711.8443, 2.0, 1.52499),  # 5
        (18.5566, 3.0071, None),
        (21.2618, 11.4964, 1.49199),
        (-75.5392, 7.5646, None),
        (-72.5633, 15.0, 1.72766),
        (-14.0996, 0.5892, None),  # 10
        (-14.0515, 2.0, 1.8246),
        (283.2155, 1.5383, None),
        (311.8789, 7.6969, 1.59427),
        (-26.569, d14, None),
        (75.4949, 9.71, 1.487),  # 15
        (-52.2881, 17.4884, None),
        (-34.4224, 3.0, 1.66488),
        (155.6223, d18, None),
        (-233.6455, 10.276, 1.8467),
        (-48.5553, 0.2, None),  # 20
        (204.3209, 8.9412, 1.8467),
        (-129.798, 0.2, None),
        (52.8037, 10.0893, 1.8467),
        (118.3083, 31.4312, None),
        (-129.1771, 6.7237, 1.48923),  # 25
        (-43.5794, 0.9637, None),
        (-46.5583, 2.0, 1.74151),
        (46.7198, 71.9955, None),
        (-1609.7027, 8.6415, 1.72562),
        (-82.3263, 97.9583, None),  # 30
        (159.1833, 2.0, 1.59089),
        (78.5592, 12.8653, None),
        (123.0805, 4.5393, 1.8467),
        (-738.2322, 39.8854, None),
        (0.0, 62.5452, None),  # 35
        (113.8137, 2.0, 1.80499),
        (59.8294, 7.7028, None),
        (104.6056, 8.5998, 1.55032),
        (-61.8523, 0.2, None),
        (-84.8638, 2.0, 1.80397),  # 40
        (87.695, 0.5027, None),
        (87.8524, 9.8619, 1.55032),
        (-59.6784, 0.9118, None),
        (-55.2703, 2.5, 1.80262),
        (-114.3682, 0.2, None),  # 45
        (88.8784, 6.9343, 1.73116),
        (-261.4075, 10.0, None),
        (0.0, 95.0, 1.5168),
        (0.0, d49, None),  # 49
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
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
print(json.dumps(out))
