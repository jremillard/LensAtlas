"""US11314043B2/embodiment-1: camera lens, 6 elements, 2.415 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.415 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.87, 0.74, (1.7, 56.4)),  # 1
    (3.36, 2.98, None),
    (-15.42, 0.73, (1.52, 64.2)),
    (4.61, 1.32, None),
    (7.96, 1.46, (1.85, 32.2)),  # 5
    (-21.91, 3.48, None),
    (0.0, 1.06, None),  # 7: stop
    (19.23, 1.78, (1.7, 55.4)),
    (-3.0, 0.6, (1.92, 20.9)),
    (-7.01, 0.11, None),  # 10
    (9.95, 1.08, (1.84, 43.1)),
    (-45.25, 0.0, None),
    (0.0, 0.4, (1.52, 64.2)),
    (0.0, 4.94, None),
    (0.0, 0.4, (1.52, 64.2)),  # 15
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 9, 6: 11}  # number: front surface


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


# RayOptics gives the rear focal length. The image is in glass: divide by its index to get 1 / power.
lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl / 1.52}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
