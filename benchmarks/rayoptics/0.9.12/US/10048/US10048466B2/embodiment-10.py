"""US10048466B2/embodiment-10: wide-angle lens, 7 elements, 2.88 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.88 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.354, 1.03, (1.8, 42.2)),  # 1
    (3.446, 2.88, None),
    (9.988, 0.82, (1.62, 60.3)),
    (3.422, 0.9, None),
    (6.978, 3.94, (1.923, 18.9)),  # 5
    (5.332, 0.25, None),
    (0.0, 0.27, None),  # 7: stop
    (8.101, 2.82, (1.804, 46.6)),
    (-5.422, 1.63, None),
    (10.975, 3.52, (1.62, 60.3)),  # 10
    (-3.462, 0.01, (1.514, 38.8)),
    (-3.461, 0.6, (1.847, 23.8)),
    (-8.798, 0.5, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.5, None),  # 15
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 3.53, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 7: 12}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
