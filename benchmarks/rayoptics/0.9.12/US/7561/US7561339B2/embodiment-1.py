"""US7561339B2/embodiment-1: stereo microscope objective, 8 elements, 50 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given here
EPD = 2.5009

ROWS = [  # radius (0 is flat), thickness, index
    (-39.2423, 5.8, 1.65803),  # 1
    (258.513, 8.9, 1.791789),
    (-95.0314, 0.92221, None),
    (294.273, 11.5, 1.49845),
    (-73.9179, 0.15, None),  # 5
    (386.817, 6.6, 1.61664),
    (51.9582, 17.9, 1.49845),
    (-131.4635, 0.15, None),
    (81.166, 17.25, 1.49845),
    (-69.2826, 7.5, 1.677629),  # 10
    (515.789, 10.5, None),
    (39.2423, 13.1, 1.53019),
    (334.943, 31.99693, None),
]


def build(table, epd, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {}
out["f"] = float(lens.fl_obj)
out["bf"] = float(lens.bfl)
print(json.dumps(out))
