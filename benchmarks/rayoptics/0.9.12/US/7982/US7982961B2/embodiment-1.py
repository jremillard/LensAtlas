"""US7982961B2/embodiment-1: microscope objective, 14 elements, 8.99 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 16.182

ROWS = [  # radius (0 is flat), thickness, index
    (13.0968, 4.4853, 1.72342),  # 1
    (-101.1055, 1.0, 1.618),
    (9.5671, 5.0, None),
    (-11.8879, 3.6893, 1.673),
    (-48.103, 5.071, 1.43875),  # 5
    (-43.4784, 1.0, None),
    (45.9999, 4.0205, 1.43875),
    (-34.826, 2.0, 1.63775),
    (-26.1185, 1.0, None),
    (-69.0762, 5.7901, 1.43875),  # 10
    (-11.79, 1.2435, 1.63775),
    (-38.3576, 0.1, None),
    (16.7512, 7.1229, 1.43875),
    (-35.3625, 2.0, 1.63775),
    (12.2819, 6.17, 1.497),  # 15
    (-357.0144, 0.1, None),
    (19.4119, 2.8626, 1.56907),
    (133.0183, 0.1, None),
    (9.7426, 4.0131, 1.56907),
    (14.85, 0.0447, None),  # 20
    (8.4262, 7.6651, 1.883),
    (5.4934, 1.0275, None),
    (0.0, 0.17, 1.521),
]


def build(rows, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == min(STOP, len(rows)):
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS)
out = {}
out["f"] = float(lens.fl_obj)  # 1 / power, also if the last medium is not air
out["bf"] = float(lens.bfl)
print(json.dumps(out))
