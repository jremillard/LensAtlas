"""US9678412B2/example-8: zoom lens, 18 elements, 23.7 to 17.15 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26

POSITIONS = {  # focal length, F-number, d13, d17, d21, d26, d36
    1: (23.7, 2.5, 7.61, 7.35, 32.96, 17.22, 6.88),
    2: (20.16, 2.5, 25.26, 4.8, 17.85, 20.49, 3.6),
    3: (17.15, 2.5, 40.09, 3.88, 3.95, 23.1, 1.0),
}


def rows(d13, d17, d21, d26, d36):
    """Surfaces 1 to 42: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.0, None),  # 1
        (141.53, 3.66, (1.6385, 55.45)),
        (33.93, 18.16, None),
        (-627.7, 2.91, (1.6031, 60.69)),
        (79.73, 5.25, None),  # 5
        (694.43, 8.22, (1.7408, 27.76)),
        (-73.82, 6.91, None),
        (112.53, 2.62, (1.8052, 25.46)),
        (39.49, 14.9, None),
        (84.43, 15.41, (1.5168, 64.2)),  # 10
        (-41.38, 1.0, None),
        (-109.83, 2.36, (1.6031, 60.69)),
        (49.19, d13, None),
        (1538.65, 5.25, (1.5168, 64.2)),
        (-65.39, 28.58, None),  # 15
        (-43.69, 1.98, (1.7234, 37.99)),
        (-2165.25, d17, None),
        (-208.65, 7.79, (1.5174, 52.15)),
        (-36.96, 1.0, None),
        (62.26, 5.74, (1.5168, 64.2)),  # 20
        (-675.14, d21, None),
        (-100.6, 1.65, (1.497, 81.61)),
        (32.9, 2.41, None),
        (36.44, 4.22, (1.699, 30.05)),
        (307.65, 7.52, None),  # 25
        (0.0, d26, None),  # 26: stop
        (-193.78, 4.68, (1.497, 81.61)),
        (-30.48, 2.51, None),
        (-27.05, 1.51, (1.8061, 40.73)),
        (112.25, 8.29, None),  # 30
        (61.09, 8.48, (1.497, 81.61)),
        (-45.39, 0.2, None),
        (743.65, 2.18, (1.834, 37.35)),
        (41.64, 3.4, None),
        (58.38, 8.77, (1.497, 81.61)),  # 35
        (-60.02, d36, None),
        (62.16, 6.68, (1.497, 81.61)),
        (-136.99, 10.21, None),
        (0.0, 70.0, (1.5168, 64.2)),
        (0.0, 5.0, None),  # 40
        (0.0, 3.0, (1.4875, 70.44)),
        (0.0, 0.5, None),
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
    # From surface 38, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[37:-1])
    )
print(json.dumps(out))
