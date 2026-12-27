"""US8355215B2/example-3: camera lens, 6 elements, 8.76 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 8.76 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.499, 1.8, (1.58913, 61.1)),  # 1
    (4.2069, 1.7998, None),
    (7.5545, 3.0042, (1.883, 40.8)),
    (-19.9847, 0.2694, None),
    (0.0, 0.7086, None),  # 5: stop
    (-9.2005, 0.8, (1.92286, 18.9)),
    (14.2958, 0.4, None),
    (0.0, 2.9, (1.883, 40.8)),
    (-6.8453, 0.15, None),
    (23.0023, 3.0, (1.883, 40.8)),  # 10
    (-12.0003, 1.0, None),
    (-7.1995, 0.8, (1.76182, 26.5)),
    (-71.2875, 4.2478, None),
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
