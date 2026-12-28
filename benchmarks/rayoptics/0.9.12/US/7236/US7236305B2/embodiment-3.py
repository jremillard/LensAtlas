"""US7236305B2/embodiment-3: zoom lens, 30 elements, 10 to 441.1 mm, f/1.8 to 3.1. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 30

POSITIONS = {  # focal length, F-number, d12, d19, d29
    1: (10.0, 1.8, 2.4, 176.2, 3.3),
    2: (441.1, 3.1, 121.4, 0.14, 60.36),
}


def rows(d12, d19, d29):
    """Surfaces 1 to 58: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (262.527, 5.5, (1.83932, 37.2)),  # 1
        (148.298, 0.2, None),
        (146.31, 19.47, (1.43496, 95.1)),
        (1711.919, 11.35, None),
        (446.535, 12.04, (1.43496, 95.1)),  # 5
        (-528.168, 0.07, None),
        (-522.929, 5.0, (1.77621, 49.6)),
        (-7601.809, 0.3, None),
        (189.702, 18.57, (1.43496, 95.1)),
        (-890.21, 0.3, None),  # 10
        (149.88, 11.18, (1.49845, 81.6)),
        (393.239, d12, None),
        (521.146, 2.0, (1.77621, 49.6)),
        (53.105, 4.73, None),
        (-148.563, 1.8, (1.77621, 49.6)),  # 15
        (51.373, 6.72, None),
        (-66.261, 1.8, (1.79025, 50)),
        (47.388, 7.8, (1.93306, 21.3)),
        (-366.607, d19, None),
        (633.05, 6.36, (1.43985, 95)),  # 20
        (-113.045, 0.3, None),
        (201.15, 2.5, (1.65223, 33.8)),
        (53.11, 13.6, (1.59143, 61.2)),
        (-155.23, 0.2, None),
        (131.701, 13.0, (1.62032, 63.4)),  # 25
        (-75.433, 2.5, (1.85501, 23.9)),
        (-155.034, 0.2, None),
        (95.626, 4.25, (1.48915, 70.2)),
        (293.766, d29, None),
        (0.0, 3.29, None),  # 30: stop
        (-98.009, 1.8, (1.88814, 40.8)),
        (42.998, 0.2, None),
        (30.611, 9.58, (1.74618, 28.3)),
        (-32.609, 1.8, (1.88814, 40.8)),
        (96.858, 6.25, None),  # 35
        (-27.332, 2.0, (1.88815, 40.8)),
        (-712.507, 1.75, None),
        (-84.473, 5.37, (1.62409, 36.3)),
        (-23.31, 1.0, None),
        (0.0, 30.0, (1.83945, 42.7)),  # 40
        (0.0, 2.8, None),
        (-367.543, 1.5, (1.88815, 40.8)),
        (90.041, 6.63, (1.62409, 36.3)),
        (451.316, 0.22, None),
        (115.987, 24.15, (1.65222, 33.8)),  # 45
        (-222.086, 5.77, None),
        (-169.041, 12.14, (1.48915, 70.2)),
        (-36.461, 0.15, None),
        (-71.551, 5.79, (1.52033, 58.9)),
        (-25.706, 1.3, (1.88815, 40.8)),  # 50
        (-119.534, 0.15, None),
        (60.617, 8.17, (1.51825, 64.1)),
        (-48.565, 0.67, None),
        (62.069, 8.36, (1.48915, 70.2)),
        (-41.319, 2.69, (1.88815, 40.8)),  # 55
        (-311.087, 5.0, None),
        (0.0, 50.0, (1.51825, 64.2)),
        (0.0, 8.306416, None),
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
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
