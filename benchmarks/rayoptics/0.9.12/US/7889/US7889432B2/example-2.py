"""US7889432B2/example-2: microscope objective, 16 elements, 5 mm, NA 1.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 11.5

ROWS = [  # radius (0 is flat), thickness, index
    (10.1886, 3.5, 1.8044),  # 1
    (-36.3621, 2.4, 1.6516),
    (6.0286, 3.7, None),
    (-5.7001, 4.9, 1.6968),
    (100.8951, 5.0, 1.49782),  # 5
    (-8.8639, 0.15, None),
    (-27.7207, 1.0, 1.816),
    (36.1556, 5.3, 1.43425),
    (-12.105, 1.2, 1.56384),
    (-15.2914, 0.6, None),  # 10
    (19.379, 7.7, 1.43385),
    (-14.2255, 1.0, 1.816),
    (-117.3791, 0.15, None),
    (20.324, 7.6, 1.43425),
    (-16.8679, 1.0, 1.7432),  # 15
    (-38.1788, 0.2, None),
    (16.8775, 8.4, 1.49782),
    (-13.6111, 1.0, 1.51742),
    (-197.105, 0.15, None),
    (7.9348, 3.1, 1.49782),  # 20
    (14.2897, 0.15, None),
    (4.5203, 4.2, 1.83481),
    (1.801, 0.85, 1.4585),
    (0.0, 0.63, 1.33255),
    (0.0, 0.17, 1.52439),  # 25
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
