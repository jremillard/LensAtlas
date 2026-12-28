"""US7158310B2/embodiment-1: microscope objective, 8 elements, 45 mm, NA 0.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius (0 is flat), thickness, index
    (24.9502, 4.2171, 1.497),  # 1
    (-15.5159, 1.2469, 1.48749),
    (56.7065, 0.35, None),
    (11.3589, 4.7695, 1.497),
    (269.1995, 0.2307, None),  # 5
    (7.5362, 3.2971, 1.43875),
    (-511.8307, 1.8582, 1.7725),
    (4.8583, 4.9712, None),
    (-7.6802, 1.4037, 1.741),
    (11.4327, 8.3841, 1.497),  # 10
    (-11.9099, 1.1909, None),
    (18.0816, 3.3114, 1.51633),
    (-23.51, 13.327, None),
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
