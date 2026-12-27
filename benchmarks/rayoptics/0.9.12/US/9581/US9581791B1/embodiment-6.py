"""US9581791B1/embodiment-6: camera lens, 6 elements, 3.781 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.781 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (46.71018026, 2.091, (1.833, 42.77)),  # 1
    (4.696281858, 7.479, None),
    (7.184392586, 0.5, (1.556, 54.23)),
    (4.073260152, 0.778, None),
    (7.459085455, 4.0, (1.847, 23.8)),  # 5
    (9.712976733, 0.424, None),
    (0.0, 0.1, None),  # 7: stop
    (8.792717395, 3.223, (1.66, 49.91)),
    (-6.169926191, 0.1, None),
    (11.64308311, 2.652, (1.605, 53.87)),  # 10
    (-3.926490864, 1.491, (1.847, 23.8)),
    (-146.0787985, 0.102, None),
    (0.0, 1.5, (1.517, 64.13)),
    (0.0, 5.387, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 11}  # number: front surface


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
