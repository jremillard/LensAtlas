"""US11086116B2/objective-2: microscope objective, 15 elements, 4.4999 mm, NA 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 12.5997

ROWS = [  # radius (0 is flat), thickness, index
    (9.7165, 1.9211, 1.8629),  # 1
    (12.4297, 0.1543, None),
    (9.4625, 2.4163, 2.01169),
    (11.8178, 1.428, None),
    (14.9856, 1.6889, 1.92336),  # 5
    (4.7006, 4.4902, None),
    (-4.5329, 0.9597, 1.64132),
    (63.0583, 4.834, 1.57098),
    (-7.07, 0.1, None),
    (26.8537, 5.1722, 1.43986),  # 10
    (-8.7011, 0.5499, 1.64132),
    (25.747, 3.3108, 1.43986),
    (-20.849, 0.2, None),
    (14.5521, 4.8864, 1.57098),
    (-36.3121, 0.55, 1.67717),  # 15
    (10.6868, 5.8926, 1.43986),
    (-28.3662, 0.1291, None),
    (14.0215, 3.3954, 1.57098),
    (-148.2292, 0.125, None),
    (5.1311, 3.0356, 1.83945),  # 20
    (5.3154, 0.125, None),
    (4.4542, 3.4899, 2.01169),
    (1.5569, 0.4, 1.52458),
    (0.0, 0.1582, 1.51793),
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
