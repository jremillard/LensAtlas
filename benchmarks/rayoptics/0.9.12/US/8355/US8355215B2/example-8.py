"""US8355215B2/example-8: camera lens, 6 elements, 8.86 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 8.86 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.4973, 2.0033, (1.58913, 61.1)),  # 1
    (4.2136, 2.2154, None),
    (7.9815, 3.0096, (1.883, 40.8)),
    (-19.8735, 0.9631, None),
    (-9.2018, 0.8, (1.92286, 18.9)),  # 5
    (15.6716, 0.4, None),
    (0.0, 0.0, None),  # 7: stop
    (0.0, 2.9, (1.883, 40.8)),
    (-7.0728, 0.15, None),
    (22.9998, 3.0, (1.883, 40.8)),  # 10
    (-12.0003, 1.0, None),
    (-7.0686, 0.8, (1.76182, 26.5)),
    (-59.9968, 4.5488, None),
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
