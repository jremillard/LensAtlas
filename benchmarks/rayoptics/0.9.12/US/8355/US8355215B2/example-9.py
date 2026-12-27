"""US8355215B2/example-9: camera lens, 6 elements, 8.88 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 8.88 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (13.0612, 2.2321, (1.58913, 61.1)),  # 1
    (5.147, 1.2341, None),
    (7.5618, 2.7, (1.883, 40.8)),
    (-29.034, 1.7515, None),
    (-6.5625, 0.8, (1.92286, 18.9)),  # 5
    (19.8827, 0.2, None),
    (0.0, 0.2, None),  # 7: stop
    (0.0, 2.9, (1.85026, 32.3)),
    (-6.5508, 0.15, None),
    (11.0028, 3.0323, (1.755, 52.3)),  # 10
    (-11.0028, 1.0, None),
    (-7.4992, 0.9087, (1.84666, 23.8)),
    (-69.4406, 4.3025, None),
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
