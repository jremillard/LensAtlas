"""US7911705B2/example-2: zoom lens, 17 elements, 42.51 to 31.1 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23

POSITIONS = {  # focal length, F-number, d12, d18, d22
    1: (42.51, 2.5, 64.135, 68.375, 4.016),
    2: (36.8, 2.5, 87.52, 36.046, 12.96),
    3: (31.1, 2.5, 119.446, 4.048, 13.031),
}


def rows(d12, d18, d22):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (145.914, 13.688, (1.5168, 64.2)),  # 1
        (4111.673, 0.3, None),
        (126.7, 5.0, (1.62299, 58.12)),
        (59.838, 17.863, None),
        (-487.327, 4.0, (1.62299, 58.12)),  # 5
        (69.775, 16.99, None),
        (-135.987, 3.5, (1.48749, 70.44)),
        (110.92, 13.163, None),
        (-297.722, 4.0, (1.62004, 36.29)),
        (182.301, 2.692, None),  # 10
        (167.869, 15.859, (1.713, 53.94)),
        (-86.701, d12, None),
        (-82.787, 3.5, (1.53172, 48.84)),
        (158.884, 2.082, None),
        (168.714, 12.878, (1.48749, 70.44)),  # 15
        (-77.261, 0.3, None),
        (143.584, 7.702, (1.497, 81.61)),
        (-379.331, d18, None),
        (-196.436, 2.5, (1.497, 81.61)),
        (75.757, 20.746, None),  # 20
        (117.572, 6.032, (1.6727, 32.17)),
        (34246.575, d22, None),
        (0.0, 31.325, None),  # 23: stop
        (-7727.975, 3.5, (1.48749, 70.44)),
        (59.705, 3.113, None),  # 25
        (65.511, 10.307, (1.497, 81.61)),
        (-120.777, 50.798, None),
        (118.67, 9.002, (1.497, 81.61)),
        (-71.036, 1.607, None),
        (-76.12, 3.0, (1.8061, 40.72)),  # 30
        (62.865, 4.142, None),
        (83.25, 7.796, (1.497, 81.61)),
        (-260.727, 0.8, None),
        (76.999, 9.968, (1.497, 81.61)),
        (-114.817, 15.3, None),  # 35
        (0.0, 85.0, (1.5168, 64.2)),
        (0.0, 3.0, None),
        (0.0, 3.0, (1.48749, 70.44)),
        (0.0, 2.0, None),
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
