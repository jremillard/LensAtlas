"""US8081390B2/example-7: zoom lens, 16 elements, 82.4 to 388.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18  # not given in the patent

POSITIONS = {  # focal length, F-number, d5, d12, d18, d20, d25, d28; F/4 is assumed, no result depends on it
    1: (82.4, 4.0, 4.7, 20.1, 10.67, 49.33, 29.01, 42.308839),
    2: (200.0, 4.0, 46.24, 12.05, 18.72, 36.64, 17.69, 66.32236),
    3: (388.2, 4.0, 65.78, 2.1, 28.66, 40.26, 3.74, 76.677391),
}


def rows(d5, d12, d18, d20, d25, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (210.0261, 3.6, (1.79504, 28.7)),  # 1
        (108.061, 9.5, (1.49782, 82.6)),
        (-289.7806, 0.2, None),
        (89.095, 7.7, (1.49782, 82.6)),
        (500.5026, d5, None),  # 5
        (-391.4927, 1.8, (1.83481, 42.7)),
        (85.9119, 4.0, None),
        (-125.7195, 1.7, (1.72916, 54.7)),
        (48.2861, 5.0, (1.7847, 26.3)),
        (-158.0961, 5.2, None),  # 10
        (-75.2204, 2.0, (1.734, 51.5)),
        (149.3048, d12, None),
        (70.071, 5.5, (1.60311, 60.7)),
        (4661.8783, 0.2, None),
        (145.0522, 5.2, (1.49782, 82.6)),  # 15
        (-54.0568, 2.0, (1.80809, 22.8)),
        (-69.0322, 1.6, None),
        (0.0, d18, None),  # 18: stop
        (-36.9445, 2.5, (1.48749, 70.5)),
        (-64.3707, d20, None),  # 20
        (178.9643, 2.9, (1.48749, 70.5)),
        (-80.2954, 0.2, None),
        (57.3464, 5.1, (1.48749, 70.5)),
        (-49.2038, 1.5, (1.80518, 25.4)),
        (-129.8402, d25, None),  # 25
        (-200.1086, 4.0, (1.80518, 25.4)),
        (-30.0256, 1.4, (1.795, 45.3)),
        (54.313, d28, None),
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
