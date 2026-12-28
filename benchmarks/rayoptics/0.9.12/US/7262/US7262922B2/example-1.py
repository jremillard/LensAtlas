"""US7262922B2/example-1: microscope objective, 16 elements, 3.339 mm, NA 1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8.0136

ROWS = [  # radius (0 is flat), thickness, index
    (8.3147, 3.4, 1.65412),  # 1
    (0.0, 5.406, 1.6968),
    (4.3737, 3.06, None),
    (-3.5807, 6.482, 1.56384),
    (60.0, 4.378, 1.49782),  # 5
    (-7.7784, 0.2, None),
    (-26.7738, 1.0, 1.6134),
    (12.3963, 6.81, 1.43385),
    (-8.935, 1.5, 1.755),
    (-12.7744, 0.2, None),  # 10
    (16.2293, 6.801, 1.43385),
    (-13.1388, 1.0, 1.64),
    (81.653, 1.0, None),
    (16.3408, 6.69, 1.43385),
    (-12.9423, 1.0, 1.56384),  # 15
    (-63.7879, 0.15, None),
    (11.4194, 7.085, 1.49782),
    (-11.5315, 1.0, 1.51742),
    (29.0367, 0.15, None),
    (6.3002, 2.65, 1.5924),  # 20
    (14.8612, 0.1, None),
    (3.0349, 2.8, 1.816),
    (1.1, 0.7, 1.4585),
    (29.3564, 0.27, 1.33249),
    (0.0, 0.17, 1.52216),  # 25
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
