"""US6519092B2/embodiment-2: microscope objective, 15 elements, 2 mm, NA 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.6

ROWS = [  # radius (0 is flat), thickness, index
    (-11.351, 1.0, 1.77279),  # 1
    (7.822, 3.0, 1.80518),
    (-7.657, 1.0, 1.77279),
    (115.034, 13.659, None),
    (-20.929, 1.5, 1.67163),  # 5
    (24.314, 5.74, 1.43385),
    (-9.019, 1.5, 1.7495),
    (-13.722, 0.2, None),
    (28.918, 7.597, 1.43385),
    (-11.981, 1.0, 1.61266),  # 10
    (-25.434, 0.2, None),
    (16.862, 8.227, 1.43385),
    (-18.68, 1.0, 1.60342),
    (151.459, 0.2, None),
    (12.157, 7.77, 1.49782),  # 15
    (-20.752, 1.0, 1.52682),
    (28.872, 0.15, None),
    (6.818, 3.261, 1.603),
    (12.476, 0.1, None),
    (3.32, 3.3, 2.0224),  # 20
    (1.113, 0.6, 1.51823),
    (0.0, 0.15, 1.51536),
    (0.0, 0.17, 1.52216),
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
