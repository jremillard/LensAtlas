"""US8081390B2/example-4: zoom lens, 17 elements, 82.4 to 388 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19  # not given in the patent

POSITIONS = {  # focal length, F-number, d5, d13, d19, d21, d26, d29; F/4 is assumed, no result depends on it
    1: (82.4, 4.0, 2.1, 19.7, 4.21, 44.33, 28.57, 44.505165),
    2: (200.0, 4.0, 47.91, 10.87, 13.04, 30.88, 18.11, 68.416115),
    3: (388.0, 4.0, 70.18, 1.66, 22.25, 32.19, 3.6, 81.625096),
}


def rows(d5, d13, d19, d21, d26, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (162.525, 3.6, (1.80518, 25.4)),  # 1
        (102.0845, 9.5, (1.49782, 82.6)),
        (-305.2951, 0.2, None),
        (80.2939, 7.7, (1.49782, 82.6)),
        (156.1211, d5, None),  # 5
        (161.2325, 3.8, (1.80518, 25.4)),
        (-76.8951, 1.8, (1.8061, 40.9)),
        (31.002, 4.0, None),
        (33.5194, 1.7, (1.64, 60.1)),
        (23.4523, 6.0, (1.80384, 33.9)),  # 10
        (55.056, 5.2, None),
        (-47.9871, 2.0, (1.795, 45.3)),
        (265.2947, d13, None),
        (76.049, 5.5, (1.64, 60.1)),
        (-51.9825, 0.2, None),  # 15
        (44.9819, 5.2, (1.49782, 82.6)),
        (-78.7748, 2.0, (1.7725, 49.6)),
        (61.4549, 2.5, None),
        (0.0, d19, None),  # 19: stop
        (-26.1736, 2.5, (1.62041, 60.3)),  # 20
        (-32.6385, d21, None),
        (180.5887, 5.1, (1.48749, 70.5)),
        (-29.41, 1.5, (1.80518, 25.4)),
        (-47.8428, 0.2, None),
        (60.3197, 2.9, (1.48749, 70.5)),  # 25
        (-609.3087, d26, None),
        (-245.3301, 1.4, (1.795, 45.3)),
        (24.44, 4.0, (1.80518, 25.4)),
        (64.3269, d29, None),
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
