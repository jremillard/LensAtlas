"""US7869132B2/embodiment-4: microscope objective, 12 elements, 7.134 mm, NA 1.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 14.9815

ROWS = [  # radius (0 is flat), thickness, index
    (9.7731, 3.0, 1.673),  # 1
    (10.7329, 14.8078, None),
    (-5.9115, 2.2, 1.741),
    (-160.6704, 10.2209, 1.497),
    (-10.6159, 0.2701, None),  # 5
    (24.7961, 1.9, 1.673),
    (13.1562, 9.5309, 1.43875),
    (-14.9377, 1.9, 1.741),
    (-42.8888, 0.5098, None),
    (18.7485, 9.7803, 1.43875),  # 10
    (-13.2047, 1.9, 1.673),
    (-66.3182, 5.2839, 1.43875),
    (-19.6651, 0.8915, None),
    (11.5946, 3.2799, 1.56907),
    (28.0186, 0.3535, None),  # 15
    (6.3534, 4.4108, 1.7725),
    (6.0537, 1.5, 1.45847),
    (0.0, 1.8048, 1.33422),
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
