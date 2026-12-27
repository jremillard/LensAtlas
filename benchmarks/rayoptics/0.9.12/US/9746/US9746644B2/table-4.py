"""US9746644B2/table-4: camera lens, 7 elements, 3.773 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.773 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (91.9059304, 10.0, (1.702, 41.15)),  # 1
    (11.54781947, 8.786, None),
    (-25.49434231, 2.813, (1.497, 81.61)),
    (11.28795431, 3.135, None),
    (79.75428662, 24.953, (2.001, 29.13)),  # 5
    (-20.70987422, 3.682, None),
    (0.0, -1.169, None),  # 7: stop
    (10.31965728, 10.0, (1.497, 81.61)),
    (-9.486835121, 0.072, None),
    (-9.486835121, 2.04, (2.003, 19.32)),  # 10
    (15.69633821, 0.915, None),
    (26.46228192, 4.02, (1.85, 32.27)),
    (-15.63539952, 0.482, None),
    (12.15684657, 8.402, (2.001, 29.13)),
    (27.87626561, 1.0, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.592, None),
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
