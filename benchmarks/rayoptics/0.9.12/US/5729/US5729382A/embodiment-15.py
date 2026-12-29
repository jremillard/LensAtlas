"""US5729382A/embodiment-15: eyepiece, 7 elements, 41.67 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.20874

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 32.0, None),  # 1: stop
    (-393.39352, 10.0, 1.48749),
    (1065.13991, 3.0, None),
    (53.43526, 8.364285, 1.72916),
    (-188.98746, 9.339455, None),  # 5
    (-30.8101, 4.0, 1.76182),
    (821.18509, 18.908563, 1.816),
    (-44.36187, 11.349575, None),
    (96.37447, 9.255946, 1.85026),
    (-123.37158, 0.5, None),  # 10
    (29.92467, 15.282176, 1.48749),
    (-38.30857, 3.0, 1.84666),
    (34.06918, 9.99989, None),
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
print(json.dumps(out))
