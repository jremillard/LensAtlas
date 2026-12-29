"""US7561339B2/embodiment-2: stereo microscope objective, 6 elements, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given here
EPD = 47.0

ROWS = [  # radius (0 is flat), thickness, index
    (-51.9582, 4.0, 1.61664),  # 1
    (107.4637, 12.0, 1.48794),
    (-71.2767, 0.05, None),
    (191.127, 12.0, 1.66883),
    (-244.083, 0.4, None),  # 5
    (77.7439, 16.06, 1.53019),
    (-344.713, 8.158, None),
    (88.2252, 4.0, 1.61664),
    (30.0675, 14.46, 1.48794),
    (258.513, 61.806, None),  # 10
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
