"""US10007086B2/embodiment-7: camera lens, 10 elements, 3.67 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.67 / 1.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.558, 0.8, (1.77, 44.1)),  # 1
    (2.598, 1.863, None),
    (-15.029, 0.619, (1.697, 29.5)),
    (7.467, 0.01, (1.502, 38.8)),
    (7.467, 1.789, (1.993, 29.1)),  # 5
    (-13.068, 0.1, None),
    (0.0, 0.1, None),  # 7: stop
    (9.13, 1.814, (1.789, 40.6)),
    (-7.088, 0.01, (1.502, 38.8)),
    (-7.088, 0.6, (1.993, 29.1)),  # 10
    (10.084, 0.476, None),
    (-16.775, 2.198, (1.789, 40.6)),
    (-5.482, 0.1, None),
    (32.709, 1.634, (1.789, 40.6)),
    (-14.789, 0.1, None),  # 15
    (8.596, 2.787, (1.789, 40.6)),
    (13.556, 1.5, None),
    (0.0, 0.4, (1.509, 64.2)),
    (0.0, 1.999, None),
]

ELEMENTS = {1: 1, 2: 3, 4: 5, 5: 8, 7: 10, 8: 12, 9: 14, 10: 16}  # number: front surface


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
