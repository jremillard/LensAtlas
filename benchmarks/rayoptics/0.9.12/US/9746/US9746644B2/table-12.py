"""US9746644B2/table-12: camera lens, 7 elements, 3.914 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.914 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (41.05852611, 3.164, (1.954, 32.32)),  # 1
    (7.480487937, 6.439, None),
    (-11.30554588, 12.282, (2.001, 29.13)),
    (-17.99057476, 0.05, None),
    (18.54440146, 1.743, (2.001, 29.13)),  # 5
    (114.1432833, 5.74, None),
    (0.0, -0.458, None),  # 7: stop
    (10.85138127, 7.389, (1.497, 81.61)),
    (-6.580784396, 0.05, None),
    (-6.708363658, 1.032, (2.003, 19.32)),  # 10
    (21.08430831, 0.4, None),
    (48.3293426, 2.077, (2.001, 29.13)),
    (-13.02094229, 1.496, None),
    (10.95958734, 6.662, (2.001, 29.13)),
    (22.65563895, 1.0, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.644, None),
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
