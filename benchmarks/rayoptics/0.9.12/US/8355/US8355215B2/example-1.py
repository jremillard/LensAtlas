"""US8355215B2/example-1: camera lens, 6 elements, 8.46 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 8.46 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.6572, 1.79, (1.58913, 61.1)),  # 1
    (3.9432, 1.67, None),
    (8.7006, 3.03, (1.883, 40.8)),
    (-18.0073, 0.37, None),
    (0.0, 0.71, None),  # 5: stop
    (-11.5705, 0.95, (1.92286, 18.9)),
    (17.0984, 0.4, None),
    (0.0, 2.9, (1.883, 40.8)),
    (-6.8482, 0.15, None),
    (22.978, 3.1, (1.883, 40.8)),  # 10
    (-11.7631, 1.08, None),
    (-7.1302, 0.83, (1.92286, 18.9)),
    (-50.0658, 4.1955, None),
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
