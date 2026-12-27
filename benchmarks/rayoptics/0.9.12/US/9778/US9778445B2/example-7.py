"""US9778445B2/example-7: zoom lens, 26 elements, 11.545 to 417.873 mm, f/2.6 to 7.03. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26

POSITIONS = {  # focal length, F-number, d8, d17, d26, d31
    1: (11.545, 2.6, 2.133, 73.033, 3.0, 40.866),
    2: (44.353, 3.41, 37.77, 37.396, 16.918, 26.948),
    3: (417.873, 7.03, 72.517, 2.649, 42.415, 1.451),
}


def rows(d8, d17, d26, d31):
    """Surfaces 1 to 48: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (78.11008, 2.01, (1.59655, 57.09)),  # 1
        (53.97995, 14.654, (1.497, 81.54)),
        (-616.58085, 0.1, None),
        (75.39809, 2.0, (1.69779, 51.11)),
        (41.90456, 14.857, (1.497, 81.54)),  # 5
        (-311.92458, 0.921, None),
        (-270.28394, 2.0, (1.67114, 57.51)),
        (189.45833, d8, None),
        (-217.65944, 1.0, (1.8, 48)),
        (43.13902, 3.179, None),  # 10
        (-62.81492, 1.0, (1.79206, 48.79)),
        (60.90021, 0.2, None),
        (44.33521, 6.539, (1.7752, 26.24)),
        (-29.88246, 0.81, (1.54111, 73.68)),
        (75.89322, 4.851, None),  # 15
        (-51.70887, 1.042, (1.79999, 43.05)),
        (101.8569, d17, None),
        (196.07246, 6.043, (1.55754, 57.41)),
        (-16.15615, 1.885, (1.90001, 38)),
        (-55.36655, 1.936, None),  # 20
        (2609.21875, 4.802, (1.68777, 44.4)),
        (-27.34466, 0.1, None),
        (62.21277, 4.565, (1.6113, 62.88)),
        (-30.11022, 0.8, (1.90001, 35.59)),
        (-172.71494, 3.0, None),  # 25
        (0.0, d26, None),  # 26: stop
        (-59.71374, 1.037, (1.82415, 39.16)),
        (69.5793, 0.753, None),
        (-57.83851, 3.887, (1.79935, 26.41)),
        (-16.92819, 0.81, (1.6614, 58.43)),  # 30
        (124.86518, d31, None),
        (28.86728, 5.403, (1.497, 81.54)),
        (-104.14424, 0.1, None),
        (45.66787, 1.0, (1.80001, 46.53)),
        (18.42902, 6.235, (1.497, 81.54)),  # 35
        (-73.62972, 1.205, None),
        (-31.37855, 1.819, (1.70672, 44.51)),
        (-46.75502, 3.5, None),
        (0.0, 1.0, (1.51633, 64.14)),
        (0.0, 16.269, None),  # 40
        (38.44402, 4.749, (1.59675, 58.49)),
        (-21.96704, 1.02, (1.65078, 34.2)),
        (-116.24212, 3.009, None),
        (-270.10686, 0.8, (1.70093, 56.45)),
        (10.44674, 4.226, (1.57143, 41.61)),  # 45
        (99.9964, 5.0, None),
        (0.0, 1.0, (1.51633, 64.14)),
        (0.0, 12.059, None),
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
