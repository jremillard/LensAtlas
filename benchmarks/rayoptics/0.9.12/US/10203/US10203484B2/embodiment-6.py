"""US10203484B2/embodiment-6: camera lens, 6 elements, 2.124 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.124 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (25.10767651, 5.0, (2.001, 29.13)),  # 1
    (6.132862678, 5.989, None),
    (815.0717393, 1.0, (1.599, 66.37)),
    (4.444833556, 5.803, None),
    (13.03307924, 5.0, (1.849, 34.26)),  # 5
    (-18.90345949, 2.151, None),
    (0.0, 2.115, None),  # 7: stop
    (13.09930283, 1.689, (1.593, 68.62)),
    (-4.530224397, 0.173, None),
    (-4.20527175, 1.0, (2.003, 19.32)),  # 10
    (-12.07694553, 0.05, None),
    (10.89874425, 1.698, (1.593, 68.62)),
    (-12.47490715, 0.169, None),
    (0.0, 1.0, (1.517, 64.13)),
    (0.0, 5.027, None),  # 15
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
