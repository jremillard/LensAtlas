"""US9753249B2/table-28: camera lens, 7 elements, 7.91 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 7.91 / 1.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.838, 1.88, (1.689, 31.1)),  # 1
    (4.039, 1.349, None),
    (21.717, 1.386, (1.804, 46.6)),
    (-33.263, 0.901, None),
    (0.0, -0.632, None),  # 5: stop
    (4.816, 1.806, (1.835, 42.7)),
    (4.36, 1.283, None),
    (-10.279, 2.766, (1.772, 49.6)),
    (-5.511, 0.1, None),
    (10.374, 3.7, (1.804, 46.6)),  # 10
    (-5.48, 0.01, (1.514, 38.8)),
    (-5.48, 3.304, (1.847, 23.8)),
    (20.794, 1.0, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.3, None),  # 15
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 1.065, None),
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
