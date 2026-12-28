"""US6501603B2/embodiment-2: microscope objective, 17 elements, 9 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 16.2

ROWS = [  # radius (0 is flat), thickness, index
    (11.9255, 4.1005, 1.62004),  # 1
    (45.357, 3.0344, 1.51633),
    (8.0054, 5.3, None),
    (-8.8947, 1.5, 1.52944),
    (27.3967, 5.65, 1.43875),  # 5
    (-10.4156, 0.15, None),
    (13.3368, 3.4676, 1.497),
    (20.995, 0.2, None),
    (9.7286, 6.65, 1.43875),
    (-14.6373, 1.45, 1.52944),  # 10
    (6.245, 5.8619, None),
    (-6.2181, 1.5, 1.6134),
    (151.8782, 5.6132, 1.43875),
    (-11.647, 0.15, None),
    (-86.7269, 5.9843, 1.43875),  # 15
    (-12.701, 0.15, None),
    (20.1886, 7.5905, 1.43875),
    (-16.2153, 2.0, 1.755),
    (-128.2655, 0.5, None),
    (16.3873, 1.95, 1.52944),  # 20
    (10.4587, 6.0, 1.497),
    (-73.1879, 0.15, None),
    (8.0909, 3.0, 1.56907),
    (8.6328, 0.2, None),
    (5.6288, 3.7143, 1.755),  # 25
    (2.297, 1.61, 1.45853),
    (0.0, 2.05, 1.333),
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
