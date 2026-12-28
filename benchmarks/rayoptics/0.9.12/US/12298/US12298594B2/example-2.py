"""US12298594B2/example-2: microscope objective, 13 elements, 3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.4  # nm
STOP = 1  # not given in the patent
EPD = 0.374999

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 21.88863, None),  # 1
    (0.0, -21.88863, None),
    (-37.79722, 2.7, 1.50135),
    (19.36264, 29.23541, None),
    (269.98836, 4.05, 1.50135),  # 5
    (-20.24852, 0.405, None),
    (38.18273, 2.7, 1.56026),
    (12.48357, 54.81131, None),
    (-19.36264, 4.05, 1.56026),
    (108.03897, 3.4062, None),  # 10
    (-129.72959, 8.1, 1.50135),
    (-36.45875, 0.405, None),
    (269.98836, 9.45, 1.50135),
    (-51.99409, 0.405, None),
    (269.98836, 4.725, 1.56026),  # 15
    (60.88181, 1.07561, None),
    (56.96619, 14.58, 1.50135),
    (-93.31116, 0.405, None),
    (78.18587, 4.05, 1.56026),
    (36.91061, 3.37633, None),  # 20
    (46.17257, 12.15, 1.50135),
    (-269.98836, 2.69887, None),
    (35.13934, 9.45, 1.50135),
    (91.81046, 0.405, None),
    (23.9463, 9.18, 1.56026),  # 25
    (38.4389, 0.405, None),
    (15.46305, 9.045, 1.56026),
    (27.5553, 7.70294, None),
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
