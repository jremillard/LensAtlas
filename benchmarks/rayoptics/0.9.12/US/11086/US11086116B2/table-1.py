"""US11086116B2/table-1: microscope objective, 15 elements, 4.4999 mm, NA 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 12.5997

ROWS = [  # radius (0 is flat), thickness, index
    (9.2174, 1.8859, 1.8629),  # 1
    (13.3247, 0.1517, None),
    (8.4408, 1.6421, 1.68082),
    (11.6567, 0.5799, None),
    (11.7911, 2.3279, 1.88815),  # 5
    (4.3629, 4.9408, None),
    (-4.6287, 1.1537, 1.64132),
    (20.2873, 5.279, 1.57098),
    (-7.3026, 0.1, None),
    (55.4175, 4.1, 1.43986),  # 10
    (-8.7006, 0.55, 1.64132),
    (19.1693, 3.9396, 1.43986),
    (-18.3595, 0.2, None),
    (15.1549, 5.0748, 1.57098),
    (-30.2053, 0.55, 1.67717),  # 15
    (11.4164, 6.488, 1.43986),
    (-21.9126, 0.125, None),
    (12.5464, 3.7417, 1.57098),
    (0.0, 0.125, None),
    (4.8951, 3.0053, 1.88815),  # 20
    (5.6526, 0.125, None),
    (3.8939, 2.5917, 1.88815),
    (1.02, 0.6, 1.51825),
    (0.0, 0.1349, 1.51793),
    (0.0, 0.17, 1.52626),  # 25
    (0.0, 0.0, None),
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
