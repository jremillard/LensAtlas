"""US12235518B2/embodiment-4: wide-angle lens, 10 elements, 9.686 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 9.686 / 1.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (13.72, 2.17, (1.8, 46)),  # 1
    (24.95, 0.14, None),
    (12.4, 0.85, (1.5, 81)),
    (5.01, 3.21, None),
    (-10.48, 0.63, (1.64, 60)),  # 5
    (17.9, 1.39, None),
    (297.91, 2.03, (1.75, 52)),
    (-10.42, 0.13, None),
    (14.48, 1.77, (1.88, 41)),
    (249.36, 0.47, None),  # 10
    (0.0, 2.16, None),  # 11: stop
    (-16.51, 0.75, (1.92, 20)),
    (30.0, 0.7, None),
    (-19.08, 3.16, (1.6, 70)),
    (-8.35, 0.15, None),  # 15
    (12.77, 3.39, (1.6, 72)),
    (-18.86, 4.57, None),
    (-8.65, 0.88, (1.6, 43)),
    (-31.74, 0.32, None),
    (19.44, 1.58, (1.9, 41)),  # 20
    (390.86, 4.57, None),
]

ELEMENTS = {
    1: 1,
    2: 3,
    3: 5,
    4: 7,
    5: 9,
    6: 12,
    7: 14,
    8: 16,
    9: 18,
    10: 20,
}  # number: front surface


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
