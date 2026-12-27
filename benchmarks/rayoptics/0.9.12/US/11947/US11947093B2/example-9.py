"""US11947093B2/example-9: zoom lens, 23 elements, 8.297 to 228.165 mm, f/1.85 to 3.44. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, d8, d17, d20, d26, d29, d41
    1: (8.297, 1.85, 1.274, 67.853, 6.598, 0.583, 30.853, 4.346),
    2: (159.712, 2.41, 60.825, 3.382, 1.438, 10.663, 30.853, 4.346),
    3: (11.853, 2.65, 1.274, 67.853, 6.598, 27.949, 1.779, 6.055),
    4: (228.165, 3.44, 60.825, 3.382, 1.438, 38.03, 1.779, 6.055),
}


def rows(d8, d17, d20, d26, d29, d41):
    """Surfaces 1 to 44: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (788.76255, 2.4, (1.89884, 30.11)),  # 1
        (101.48496, 1.5, None),
        (110.85042, 11.007, (1.437, 95.1)),
        (-224.9181, 0.12, None),
        (91.75756, 10.0, (1.55242, 75.16)),  # 5
        (-869.95342, 0.12, None),
        (73.14951, 6.25, (1.76385, 48.49)),
        (177.90288, d8, None),
        (220.45019, 0.82, (2.00098, 28.78)),
        (18.69136, 5.805, None),  # 10
        (-1243.95463, 0.913, (1.88293, 39.71)),
        (129.57392, 1.667, None),
        (-234.85146, 5.847, (1.90001, 21.28)),
        (-19.11236, 0.75, (1.86498, 41.5)),
        (94.99899, 0.4, None),  # 15
        (34.23425, 2.274, (1.78652, 29.9)),
        (82.52116, d17, None),
        (-32.16538, 0.753, (1.87493, 34.92)),
        (41.85113, 2.376, (1.98613, 16.48)),
        (-2116.04373, d20, None),  # 20
        (0.0, 2.002, None),  # 21: stop
        (-161.73937, 2.814, (1.77922, 49.32)),
        (-41.64025, 0.12, None),
        (60.90923, 5.755, (1.631, 59.46)),
        (-32.68441, 0.92, (1.89537, 22.58)),  # 25
        (-73.77845, d26, None),
        (338.06312, 3.76, (1.57594, 40.76)),
        (-42.48845, 2.012, (1.816, 46.4)),
        (100.4195, d29, None),
        (64.3624, 7.0, (1.60544, 38.54)),  # 30
        (-90.23467, 0.245, None),
        (43.58222, 6.071, (1.54841, 56.04)),
        (-162.58266, 1.062, None),
        (-407.81867, 4.58, (1.7507, 52.93)),
        (-109.12939, 1.349, (1.86247, 41.75)),  # 35
        (32.98428, 2.195, None),
        (48.99841, 8.792, (1.53515, 76.4)),
        (-26.13493, 1.2, (1.8145, 30.61)),
        (-180.73618, 0.12, None),
        (54.90069, 3.614, (1.66477, 58.26)),  # 40
        (-198.92415, d41, None),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 5.502, None),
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
