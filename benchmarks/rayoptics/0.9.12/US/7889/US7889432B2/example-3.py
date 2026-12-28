"""US7889432B2/example-3: microscope objective, 15 elements, 5 mm, NA 1.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 11

ROWS = [  # radius (0 is flat), thickness, index
    (11.3802, 5.68041, 1.67003),  # 1
    (-19.7088, 4.80118, 1.603001),
    (6.67493, 3.77414, None),
    (-4.91292, 4.36481, 1.787971),
    (-23.28817, 5.20242, 1.49782),  # 5
    (-7.59369, 0.6, None),
    (-80.82453, 0.8001, 1.816),
    (29.95761, 6.19995, 1.433852),
    (-6.77475, 0.99998, 1.734),
    (-15.84663, 0.6, None),  # 10
    (14.32769, 6.91976, 1.433852),
    (-13.06968, 1.00029, 1.816),
    (93.15791, 5.30051, 1.433852),
    (-14.26146, 0.1, None),
    (13.76313, 6.37195, 1.49782),  # 15
    (-14.34543, 0.8001, 1.7335),
    (2069.54142, 0.1, None),
    (10.25523, 2.95022, 1.603001),
    (41.7768, 0.1, None),
    (4.82991, 4.5, 1.83481),  # 20
    (2.22844, 1.0, 1.458504),
    (0.0, 0.8, 1.33255),
    (0.0, 0.17, 1.52439),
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
