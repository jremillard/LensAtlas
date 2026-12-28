"""US11513325B2/example-7: zoom lens, 16 elements, 49.521 to 103.764 mm, f/2.5 to 2.55. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 4000.0
STOP = 13

POSITIONS = {  # focal length, F-number, d4, d10, d12, d29, d33, d39
    1: (49.5209, 2.50418, 2.0, 48.0327, 49.4939, 2.0, 16.5, 1.038173),
    2: (71.7754, 2.52428, 31.0606, 25.858, 33.4964, 8.9573, 18.6541, 1.039412),
    3: (103.7644, 2.55044, 55.5593, 6.0, 16.7471, 20.0494, 19.6707, 1.039141),
}


def rows(d4, d10, d12, d29, d33, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (119.6326, 3.6, (1.738, 32.3)),  # 1
        (82.6357, 1.3742, None),
        (82.1082, 17.5478, (1.48749, 70.2)),
        (-492.9547, d4, None),
        (396.9835, 3.0, (1.4586, 90.2)),  # 5
        (52.7547, 11.5223, None),
        (498.5115, 2.3, (1.437, 95.1)),
        (48.6772, 0.2, None),
        (48.5913, 8.098, (1.83481, 42.7)),
        (97.6903, d10, None),  # 10
        (-62.4128, 2.0, (1.5168, 64.2)),
        (155.6954, d12, None),
        (0.0, 14.2712, None),  # 13: stop
        (226.4709, 5.5508, (1.497, 81.6)),
        (-94.7077, 2.7195, None),  # 15
        (-49.7582, 2.0, (1.5168, 64.2)),
        (-489.2303, 16.1082, None),
        (1212.4195, 8.5629, (1.55032, 75.5)),
        (-61.9093, 0.2, None),
        (99.1213, 6.0239, (1.5927, 35.4)),  # 20
        (-448.6253, 10.5121, None),
        (-129.1976, 2.0, (1.673, 38.3)),
        (88.9848, 2.0188, None),
        (156.0379, 7.4572, (1.437, 95.1)),
        (-92.956, 2.9371, None),  # 25
        (-56.6136, 2.2, (1.673, 38.3)),
        (-75.3718, 29.7959, None),
        (139.3874, 10.3901, (1.437, 95.1)),
        (-107.3796, d29, None),
        (72.0006, 2.2, (1.738, 32.3)),  # 30
        (52.1777, 3.4523, None),
        (79.8399, 5.931, (1.437, 95.1)),
        (485.7718, d33, None),
        (0.0, 91.0, (1.5168, 64.2)),
        (0.0, 1.0, None),  # 35
        (0.0, 1.0, (1.47401, 65.4)),
        (0.0, 1.0, None),
        (0.0, 3.0, (1.50847, 61.2)),
        (0.0, d39, None),
    ]


def build(table, epd, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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
    lens = build(table, focal / f_number, distance=OBJECT_DISTANCE)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(build(table, focal / f_number)).bfl
print(json.dumps(out))
