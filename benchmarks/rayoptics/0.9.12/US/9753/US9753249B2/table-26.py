"""US9753249B2/table-26: camera lens, 7 elements, 8.04 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 8.04 / 1.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.608, 0.75, (1.656, 29.8)),  # 1
    (4.348, 0.942, None),
    (4.976, 3.327, (1.826, 35.8)),
    (4.153, 0.837, None),
    (0.0, -0.353, None),  # 5: stop
    (6.117, 1.813, (1.804, 46.6)),
    (12.865, 2.659, None),
    (-31.902, 2.018, (1.804, 46.6)),
    (-6.932, 0.1, None),
    (8.299, 3.349, (1.805, 46.2)),  # 10
    (-6.893, 0.01, (1.514, 38.8)),
    (-6.893, 2.534, (1.851, 22.3)),
    (9.509, 1.0, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.3, None),  # 15
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 1.016, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 7: 12}  # number: front surface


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
