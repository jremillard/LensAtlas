"""US4452513A/embodiment-3: zoom lens, 15 elements, 200 to 400 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d11, d14, s14, d25
    1: (200, 4, 50.635, 56.297, 15.464, 13.964, 69.8286),
    2: (400, 4, 111.267, 3.155, 7.975, 6.475, 69.8279),
}


def rows(d5, d11, d14, s14, d25):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (239.867, 3.3, (1.75692, 31.7)),  # 1
        (140.839, 14.0, (1.49782, 82.3)),
        (-430, 0.2, None),
        (155, 7.0, (1.49782, 82.3)),
        (240.871, d5, None),  # 5
        (-366.2, 2.5, (1.78797, 47.5)),
        (143.2, 8.0, (1.7552, 27.6)),
        (-110.916, 2.2, (1.5168, 64.1)),
        (100.127, 7.5, None),
        (-117.97, 2.5, (1.80218, 44.7)),  # 10
        (-5626.023, d11, None),
        (184.117, 10.0, (1.49782, 82.3)),
        (-68.32, 1.9, (1.75692, 31.7)),
        (-123.6, s14, None),
        (0.0, d14 - s14, None),  # 15: stop
        (70.18, 11.0, (1.49782, 82.3)),
        (-130.821, 10.0, None),
        (-96.159, 3.0, (1.78797, 47.5)),
        (-900.35, 0.6, None),
        (37, 6.5, (1.5168, 64.1)),  # 20
        (41.623, 66.0, None),
        (-26.71, 2.5, (1.77279, 49.4)),
        (-81.538, 0.1, None),
        (168, 2.0, (1.7335, 51.1)),
        (72, 6.5, (1.58144, 40.8)),  # 25
        (-55.442, d25, None),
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
