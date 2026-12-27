"""US8958007B2/example-5: zoom lens, 10 elements, 18.5 to 50 mm, f/3.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d8, d10, d12, d21
    1: (18.5, 3.6, 36.33, 4.68, 2.57, 35.58),
    2: (31.11, 4.47, 13.42, 4.76, 2.5, 48.35),
    3: (50.0, 5.8, 0.78, 4.87, 2.38, 67.51),
}


def rows(d8, d10, d12, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (310.436, 3.3, (1.48749, 70.2)),  # 1
        (-230.483, 0.5, None),
        (45.088, 1.5, (1.713, 53.9)),
        (20.159, 6.05, None),
        (97.112, 1.2, (1.804, 46.6)),  # 5
        (18.611, 5.05, None),
        (22.392, 3.2, (1.78472, 25.7)),
        (41.867, d8, None),
        (43.537, 2.0, (1.51633, 64.1)),
        (-142.905, d10, None),  # 10
        (-33.034, 0.9, (1.7725, 49.6)),
        (-107.007, d12, None),
        (30.085, 3.0, (1.6779, 55.3)),
        (-48.521, 1.04, None),
        (0.0, 0.96, None),  # 15: stop
        (20.035, 2.5, (1.60311, 60.6)),
        (125.173, 0.96, None),
        (-44.652, 2.27, (1.738, 32.3)),
        (16.582, 3.66, None),
        (79.003, 2.5, (1.51742, 52.4)),  # 20
        (-24.691, d21, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
