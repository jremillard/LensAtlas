"""US9746644B2/table-28: camera lens, 7 elements, 4.533 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.533 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (25.36451391, 0.738, (1.517, 64.17)),  # 1
    (3.814840722, 4.177, None),
    (-5.869742397, 4.088, (2.001, 29.13)),
    (-7.859911743, 0.288, None),
    (0.0, -0.238, None),  # 5: stop
    (7.089738144, 0.628, (2.001, 29.13)),
    (-19.00560145, 0.085, None),
    (-13.80805002, 2.24, (1.785, 25.72)),
    (6.184277598, 0.191, None),
    (9.170687832, 2.757, (1.497, 81.61)),  # 10
    (-3.239441719, 0.089, None),
    (-3.182834401, 0.3, (2.003, 19.32)),
    (-4.929389706, 5.084, None),
    (9.455933568, 2.116, (1.702, 41.15)),
    (49.24152469, 1.5, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.685, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
