"""US5633759A/table-6: zoom lens, 13 elements, 76.9 to 292.5 mm, f/4.6 to 5.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d5, d9, s9, d19, d23
    1: (76.9, 4.6, 2.31, 32.751, 30.251, 33.954, 39.032),
    2: (154.4, 5.87, 34.36, 14.826, 12.326, 19.829, 67.2991),
    3: (292.5, 5.87, 63.275, 5.029, 2.529, 0.711, 96.0258),
}


def rows(d5, d9, s9, d19, d23):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (72.631, 5.7, (1.48749, 70.44)),  # 1
        (720.269, 0.1, None),
        (77.246, 2.5, (1.72342, 37.99)),
        (39.588, 8.68, (1.48749, 70.44)),
        (359.905, d5, None),  # 5
        (-134.793, 1.4, (1.7725, 49.62)),
        (32.71, 6.0, None),
        (44.493, 2.55, (1.75, 25.14)),
        (248.917, s9, None),
        (0.0, d9 - s9, None),  # 10: stop
        (-38.615, 1.4, (1.6968, 55.46)),
        (48.306, 2.9, (1.59551, 39.22)),
        (-96.873, 6.6, None),
        (-206.323, 2.7, (1.51823, 58.96)),
        (-42.442, 0.2, None),  # 15
        (0.0, 1.4, (1.75, 25.14)),
        (35.9, 4.7, (1.51823, 58.96)),
        (-61.261, 0.2, None),
        (45.763, 3.91, (1.51823, 58.96)),
        (-75.456, d19, None),  # 20
        (3594.536, 2.7, (1.75, 25.14)),
        (-54.749, 1.37, None),
        (-51.853, 1.4, (1.7725, 49.62)),
        (42.152, d23, None),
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
print(json.dumps(out))
