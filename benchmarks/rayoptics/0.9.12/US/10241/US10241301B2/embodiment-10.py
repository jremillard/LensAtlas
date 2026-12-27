"""US10241301B2/embodiment-10: wide-angle lens, 6 elements, 1.62 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.62 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (19.783, 2.261, (1.718, 54.5)),  # 1
    (1.926, 1.324, None),
    (22.816, 1.677, (1.657, 32.3)),
    (10.688, 0.172, None),
    (-52.228, 1.364, (1.821, 23.8)),  # 5
    (-5.403, 0.129, None),
    (0.0, 0.57, None),  # 7: stop
    (-8.338, 2.425, (1.79, 46.5)),
    (-3.979, 0.177, None),
    (9.757, 2.597, (1.727, 53.3)),  # 10
    (-18.223, 0.311, None),
    (4.186, 1.995, (1.695, 20)),
    (4.631, 0.825, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.361, None),  # 15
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
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
