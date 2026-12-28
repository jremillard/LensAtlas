"""US8988786B2/embodiment-1: zoom lens, 22 elements, 25 to 65 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 30

POSITIONS = {  # focal length, F-number, d17, d24, d29, d40
    1: (25, 2.6, 2, 23.15, 9, 49.44),
    2: (40, 2.6, 18.21, 14.96, 0.97, 49.44),
    3: (65, 2.6, 28.4, 1.5, 4.25, 49.44),
}


def rows(d17, d24, d29, d40):
    """Surfaces 1 to 40: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (113.35495, 2.1, (1.772499, 49.6)),  # 1
        (41.22933, 12.22908, None),
        (-380.22797, 2.0, (1.58913, 61.14)),
        (98.39664, 7.84168, None),
        (-92.86928, 2.0, (1.58913, 61.14)),  # 5
        (-316.72478, 2.5, None),
        (105.42501, 5.54987, (1.805181, 25.42)),
        (825.97252, 1.71834, None),
        (160.20088, 9.37829, (1.496999, 81.54)),
        (-97.0509, 10.36281, None),  # 10
        (161.98385, 2.0, (1.805181, 25.42)),
        (47.48212, 9.70418, (1.496999, 81.54)),
        (969.234, 0.15372, None),
        (86.41375, 9.27635, (1.48749, 70.23)),
        (-126.27409, 0.15372, None),  # 15
        (64.28015, 5.18222, (1.729157, 54.68)),
        (214.49049, d17, None),
        (154.04994, 1.15291, (1.772499, 49.6)),
        (25.90238, 4.64707, None),
        (-76.38966, 1.07605, (1.58913, 61.14)),  # 20
        (29.22191, 3.45874, (1.84666, 23.78)),
        (233.7032, 3.39659, None),
        (-27.39565, 0.99919, (1.58913, 61.14)),
        (-58.09515, d24, None),
        (-143.82535, 3.02257, (1.58913, 61.14)),  # 25
        (-52.50607, 0.10376, None),
        (70.73807, 5.74776, (1.496999, 81.54)),
        (-35.43497, 1.07605, (1.834, 37.16)),
        (-82.65359, d29, None),
        (0.0, 6.80013, None),  # 30: stop
        (26.04181, 4.38025, (1.651597, 58.55)),
        (51.97292, 6.78396, None),
        (296.75559, 3.92358, (1.84666, 23.78)),
        (-39.62446, 1.03762, (1.720467, 34.7)),
        (25.9303, 10.0, None),  # 35
        (52.04781, 10.35747, (1.496999, 81.54)),
        (-19.85686, 1.03762, (1.720467, 34.7)),
        (-47.53798, 0.2, None),
        (57.39627, 4.9822, (1.43875, 94.93)),
        (-348.94714, d40, None),  # 40
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
