"""US12287466B2/example-5: zoom lens, 23 elements, 48.19 to 192.76 mm, f/3.32 to 3.56. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27

POSITIONS = {  # focal length, F-number, d13, d21, d26
    1: (48.19, 3.32, 0.848, 7.056, 65.531),
    2: (192.76, 3.56, 35.361, 35.002, 3.072),
}


def rows(d13, d21, d26):
    """Surfaces 1 to 43: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (322.9958, 2.1, (1.48749, 70.24)),  # 1
        (57.9481, 1.484, None),
        (57.9395, 4.077, (1.84103, 22.98)),
        (91.8827, 7.045, None),
        (-172.2489, 2.0, (1.8515, 40.78)),  # 5
        (272.3731, 0.723, None),
        (264.7048, 6.518, (1.52614, 79.89)),
        (-105.1983, 10.771, None),
        (83.3396, 2.201, (1.8477, 22.76)),
        (53.4319, 9.635, (1.43875, 94.66)),  # 10
        (2822.6861, 0.12, None),
        (70.3074, 6.545, (1.68953, 57.02)),
        (561.4467, d13, None),
        (62.7144, 5.172, (1.5466, 46.26)),
        (-117.4499, 1.2, (1.84998, 25.5)),  # 15
        (39.6591, 5.707, None),
        (-71.1801, 1.2, (1.45372, 92.13)),
        (89.7825, 0.144, None),
        (61.1253, 5.122, (1.84587, 22.71)),
        (-101.6433, 1.211, (1.80879, 47.12)),  # 20
        (-355.6222, d21, None),
        (-129.3291, 1.01, (1.78597, 49.01)),
        (30.6379, 4.643, (1.89891, 29.61)),
        (440.6266, 0.294, None),
        (-7685.58, 1.0, (1.9, 38)),  # 25
        (81.4299, d26, None),
        (0.0, 2.0, None),  # 27: stop
        (61.2227, 2.79, (1.8072, 47.28)),
        (-310.5734, 0.12, None),
        (34.506, 7.279, (1.44209, 94.1)),  # 30
        (-35.1359, 1.2, (1.93599, 28.16)),
        (148.9861, 7.276, None),
        (375.7894, 3.423, (1.84667, 23.79)),
        (-45.4772, 2.954, None),
        (27.9761, 4.442, (1.52326, 71.53)),  # 35
        (295.6705, 1.242, (1.95375, 32.32)),
        (22.1099, 1.02, None),
        (30.8662, 2.064, (1.71317, 29.34)),
        (62.6728, 15.598, None),
        (-23.4438, 1.201, (1.59461, 65.44)),  # 40
        (-53.6425, 5.0, None),
        (0.0, 2.0, (1.51633, 64.14)),
        (0.0, 28.121, None),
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
