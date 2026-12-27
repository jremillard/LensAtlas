"""US8355215B2/example-10: camera lens, 6 elements, 8.9 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 8.9 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.0494, 2.0, (1.5168, 64.2)),  # 1
    (4.2796, 2.2967, None),
    (7.8283, 3.062, (1.883, 40.8)),
    (-21.9342, 0.9659, None),
    (-8.9071, 0.8, (1.92286, 18.9)),  # 5
    (17.0337, 0.3, None),
    (0.0, 0.1, None),  # 7: stop
    (0.0, 2.9002, (1.883, 40.8)),
    (-6.887, 0.15, None),
    (11.2181, 3.0, (1.58913, 61.1)),  # 10
    (-11.2181, 1.0, None),
    (-6.2497, 0.8, (1.7552, 27.5)),
    (-50.0, 4.2267, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
