"""US10241301B2/embodiment-8: wide-angle lens, 7 elements, 1.68 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.68 / 1.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (118.493, 0.8, (1.733, 54)),  # 1
    (3.447, 5.5, None),
    (27.211, 4.0, (1.779, 40.6)),
    (3.531, 0.177, None),
    (4.33, 2.7, (1.847, 23.8)),  # 5
    (5.212, 0.363, None),
    (0.0, 0.02, None),  # 7: stop
    (5.483, 3.0, (1.804, 46.5)),
    (-6.792, 0.06, None),
    (5.863, 3.0, (1.678, 55.2)),  # 10
    (-2.698, 0.01, (1.514, 38.8)),
    (-2.698, 1.427, (1.847, 23.8)),
    (-12.233, 0.799, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 2.263, None),  # 15
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 7: 12}  # number: front surface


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
