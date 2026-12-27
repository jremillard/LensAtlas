"""US12517323B2/table-1: camera lens, 6 elements, 4.007 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.007 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.0174, 0.675, (1.544, 56.1)),  # 1: stop
    (13.2776, 0.085, None),
    (2.8176, 0.23, (1.661, 20.38)),
    (1.9728, 0.4191, None),
    (11.4887, 0.675, (1.544, 56.1)),  # 5
    (-5.4893, 0.3015, None),
    (-1.1885, 0.34, (1.615, 25.96)),
    (-1.6206, 0.03, None),
    (2.9156, 0.5536, (1.544, 56.1)),
    (3.4481, 0.2336, None),  # 10
    (1.278, 0.4817, (1.534, 56.19)),
    (1.0558, 0.2881, None),
    (0.0, 0.21, (1.523, 65.4)),
    (0.0, 0.7, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11}  # number: front surface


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
