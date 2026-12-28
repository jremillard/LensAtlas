"""US5235465A/table-1: microscope objective, 11 elements, 6 mm, NA 0.41667. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 298.06  # nm
STOP = 1  # not given here
EPD = 4.9968

ROWS = [  # radius (0 is flat), thickness, index
    (-4.9307, 10.0, 1.488346),  # 1
    (-9.8859, 0.05, None),
    (14.527, 1.619, 1.454404),
    (-1338.191, 14.245, None),
    (-97.5948, 0.9, 1.488346),  # 5
    (5.0839, 0.05, None),
    (4.5562, 3.0, 1.454404),
    (-6.0915, 0.186, None),
    (-5.1468, 0.9, 1.488346),
    (5.0603, 0.05, None),  # 10
    (4.7863, 2.575, 1.454404),
    (-8.74, 0.05, None),
    (7.5628, 1.914, 1.454404),
    (-6.6882, 0.05, None),
    (-6.2226, 0.9, 1.488346),  # 15
    (2.5485, 0.442, None),
    (2.816, 2.16, 1.454404),
    (-3.8063, 0.081, None),
    (-3.3092, 3.405, 1.488346),
    (-5.051, 0.05, None),  # 20
    (1.5032, 1.874, 1.488346),
    (0.4995, 0.49937, None),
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
print(json.dumps(out))
