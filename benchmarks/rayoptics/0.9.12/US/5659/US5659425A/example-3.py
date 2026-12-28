"""US5659425A/example-3: microscope objective, 13 elements, 1.8 mm, NA 1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.5

ROWS = [  # radius (0 is flat), thickness, index
    (8.373, 3.6566, 1.63636),  # 1
    (-13.3645, 2.1182, 1.50378),
    (3.7102, 6.3491, None),
    (-3.6004, 7.0984, 1.52944),
    (10.9329, 5.5793, 1.43875),  # 5
    (-6.6682, 0.3, None),
    (28.1461, 0.9, 1.6445),
    (7.7983, 4.0024, 1.43875),
    (-9.7321, 1.5962, None),
    (-5.3372, 1.0954, 1.6445),  # 10
    (69.6153, 5.0826, 1.43875),
    (-7.0602, 0.2, None),
    (10.0289, 5.3, 1.43875),
    (-10.1905, 1.0, 1.7865),
    (-26.133, 0.1999, None),  # 15
    (7.3492, 3.1452, 1.56907),
    (107.1427, 0.1992, None),
    (2.9864, 3.4356, 1.7865),
    (0.736, 0.43, 1.51633),
    (0.0, 0.1329, 1.51548),  # 20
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
