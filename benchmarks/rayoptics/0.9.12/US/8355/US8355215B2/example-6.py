"""US8355215B2/example-6: camera lens, 6 elements, 8.87 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 8.87 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.4997, 2.0, (1.58913, 61.1)),  # 1
    (4.1863, 2.1989, None),
    (8.0259, 3.0022, (1.83481, 42.7)),
    (-17.7358, 0.2556, None),
    (0.0, 0.7, None),  # 5: stop
    (-8.1279, 0.8, (1.92286, 18.9)),
    (26.4571, 0.4003, None),
    (0.0, 2.9, (1.834, 37.2)),
    (-6.8778, 0.15, None),
    (15.9999, 2.85, (1.7725, 49.6)),  # 10
    (-11.0362, 1.0, None),
    (-6.1322, 0.8, (1.7552, 27.5)),
    (-69.4406, 4.4926, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
out["bf"] = first_order(lens).bfl
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
