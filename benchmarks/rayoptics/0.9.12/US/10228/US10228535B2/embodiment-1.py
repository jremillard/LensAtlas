"""US10228535B2/embodiment-1: wide-angle lens, 6 elements, 1.8 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.8 / 1.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.518, 0.8, (2.051, 17)),  # 1
    (3.118, 2.837, None),
    (5.365, 0.8, (1.654, 32.2)),
    (2.777, 0.8, None),
    (7.943, 2.256, (2.051, 17)),  # 5
    (-11.533, 0.16, None),
    (-5.895, 3.083, (2.051, 17)),
    (-5.484, -0.063, None),
    (0.0, 0.163, None),  # 9: stop
    (8.73, 3.833, (2.051, 17)),  # 10
    (-6.58, 0.286, None),
    (-3.707, 1.446, (1.816, 23.8)),
    (-6.216, 0.5, None),
    (0.0, 0.4, (1.508, 64.2)),
    (0.0, 1.2, None),  # 15
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12}  # number: front surface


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
