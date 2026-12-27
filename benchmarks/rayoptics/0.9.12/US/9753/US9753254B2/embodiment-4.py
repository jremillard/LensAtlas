"""US9753254B2/embodiment-4: telephoto lens, 4 elements, 9.76 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 9.76 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.949, 1.763, (1.544, 55.9)),  # 1
    (-7.409, 0.147, None),
    (0.0, 0.205, None),  # 3: stop
    (-2.194, 0.25, (1.639, 23.5)),
    (9.217, 2.345, None),  # 5
    (-8.927, 0.709, (1.639, 23.5)),
    (-1.991, 0.05, None),
    (-3.383, 0.25, (1.544, 55.9)),
    (2.218, 0.42, None),
    (0.0, 0.5, (1.517, 64.2)),  # 10
    (0.0, 0.856, None),
]

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
