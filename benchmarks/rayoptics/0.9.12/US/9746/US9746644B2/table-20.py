"""US9746644B2/table-20: camera lens, 7 elements, 3.831 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.831 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (28.05832437, 1.283, (1.954, 32.32)),  # 1
    (5.651125581, 5.194, None),
    (-8.135000056, 7.458, (2.001, 29.13)),
    (-13.10085429, 0.05, None),
    (16.93276835, 8.933, (1.954, 32.32)),  # 5
    (-68.44351455, 1.126, None),
    (0.0, -0.471, None),  # 7: stop
    (8.551222971, 6.092, (1.497, 81.61)),
    (-5.195931855, 0.049, None),
    (-5.336467194, 0.775, (2.003, 19.32)),  # 10
    (15.95246574, 0.417, None),
    (64.96933489, 1.429, (2.001, 29.13)),
    (-10.4343441, 1.692, None),
    (10.30584733, 2.19, (1.904, 31.32)),
    (40.84363142, 1.0, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 2.495, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
