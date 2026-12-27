"""US10228535B2/embodiment-2: wide-angle lens, 6 elements, 1.9 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.9 / 1.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (25.817, 0.8, (1.818, 23.8)),  # 1
    (2.75, 2.53, None),
    (4.858, 0.8, (1.818, 23.8)),
    (2.852, 0.573, None),
    (6.068, 2.124, (1.818, 23.8)),  # 5
    (-16.9, 0.133, None),
    (-7.843, 3.17, (1.818, 23.8)),
    (-4.452, -0.159, None),
    (0.0, 0.509, None),  # 9: stop
    (6.376, 2.253, (1.818, 23.8)),  # 10
    (-6.655, 0.182, None),
    (-4.528, 3.468, (1.818, 23.8)),
    (-8.443, 0.5, None),
    (0.0, 0.4, (1.509, 64.2)),
    (0.0, 1.217, None),  # 15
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
