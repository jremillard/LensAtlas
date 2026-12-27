"""US8630045B2/example-1: zoom lens, 14 elements, 4.57 to 89.1 mm, f/1.65 to 2.88. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d8, d15, d20, d27
    1: (4.57, 1.65, 0.9, 48.33, 15.51, 8.33),
    2: (89.1, 2.88, 46.49, 2.74, 17.52, 6.31),
}


def rows(d8, d15, d20, d27):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (495.8662, 2.0, (1.805181, 25.42)),  # 1
        (61.8722, 5.22, None),
        (254.3889, 4.3, (1.496999, 81.54)),
        (-149.6168, 0.1, None),
        (74.0147, 5.5, (1.48749, 70.23)),  # 5
        (-4649.767, 0.1, None),
        (47.5, 6.2, (1.712995, 53.87)),
        (758.7485, d8, None),
        (83.6319, 0.8, (1.882997, 40.76)),
        (9.4908, 4.5, None),  # 10
        (-39.0578, 0.7, (1.834807, 42.71)),
        (31.8462, 0.2, None),
        (18.1423, 3.81, (1.808095, 22.76)),
        (-38.1685, 0.75, (1.834807, 42.71)),
        (1688.8852, d15, None),  # 15
        (0.0, 3.5, None),  # 16: stop
        (91.4644, 2.0, (1.84666, 23.78)),
        (-63.7798, 4.01, None),
        (-20.0399, 0.8, (2.000694, 25.46)),
        (-29.0203, d20, None),  # 20
        (43.0687, 3.0, (1.603112, 60.64)),
        (-49.273, 0.1, None),
        (44.3302, 0.8, (1.84666, 23.78)),
        (16.0677, 4.21, (1.496999, 81.54)),
        (-123.4309, 0.1, None),  # 25
        (27.1428, 3.0, (1.754999, 52.32)),
        (87.0734, d27, None),
        (0.0, 12.8, (1.701546, 41.1)),
        (0.0, 3.55, (1.516798, 64.2)),
        (0.0, 2.21, None),  # 30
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
