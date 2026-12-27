"""US8958007B2/example-4: zoom lens, 10 elements, 18.5 to 50 mm, f/3.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d8, d10, d12, d19, d21
    1: (18.5, 3.6, 34.53, 5.12, 2.05, 4.47, 35.4),
    2: (30.98, 4.4, 12.66, 5.49, 1.67, 3.87, 48.41),
    3: (50.0, 5.8, 1.02, 6.05, 1.11, 2.98, 67.93),
}


def rows(d8, d10, d12, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (250.873, 3.3, (1.48749, 70.2)),  # 1
        (-262.904, 0.5, None),
        (40.809, 1.5, (1.713, 53.9)),
        (19.223, 7.02, None),
        (224.619, 1.2, (1.804, 46.6)),  # 5
        (19.278, 5.31, None),
        (24.298, 3.2, (1.78472, 25.7)),
        (54.59, d8, None),
        (49.652, 2.0, (1.51633, 64.1)),
        (-97.997, d10, None),  # 10
        (-32.8, 0.9, (1.7725, 49.6)),
        (-94.332, d12, None),
        (29.029, 3.0, (1.62299, 58.2)),
        (-38.318, 1.04, None),
        (0.0, 0.97, None),  # 15: stop
        (18.093, 2.5, (1.60311, 60.6)),
        (62.17, 0.77, None),
        (-43.475, 2.49, (1.738, 32.3)),
        (16.336, d19, None),
        (97.685, 2.5, (1.51742, 52.4)),  # 20
        (-23.503, d21, None),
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
