"""US10054779B2/embodiment-1: microscope objective, 10 elements, 27.979 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 22.3832

ROWS = [  # radius (0 is flat), thickness, index
    (18.171, 2.0, 1.75844),  # 1
    (10.82, 7.0, 1.48794),
    (73.918, 3.3, None),
    (-21.287, 12.52, 1.43985),
    (-11.713, 2.47, 1.71616),  # 5
    (-16.078, 0.1, None),
    (24.234, 2.5, 1.75844),
    (13.82, 10.4, 1.43985),
    (-17.911, 2.02, None),
    (-15.962, 3.2, 1.72539),  # 10
    (-10.984, 2.7, 1.62033),
    (17.277, 0.92, None),
    (22.386, 3.96, 1.59446),
    (-38.68, 1.507, None),
    (10.745, 7.97, 1.88815),  # 15
    (7.717, 5.95601, None),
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
