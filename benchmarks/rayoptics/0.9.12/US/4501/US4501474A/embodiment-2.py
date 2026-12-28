"""US4501474A/embodiment-2: microscope objective, 8 elements, 0.878 mm, NA 0.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.12292

ROWS = [  # radius (0 is flat), thickness, index
    (0.1933, 0.0365, 1.497),  # 1
    (-0.8237, 0.0146, 1.56444),
    (5.3797, 0.0024, None),
    (0.1338, 0.0122, 1.74),
    (0.078, 0.0603, 1.497),  # 5
    (0.1583, 0.0465, None),
    (-0.1627, 0.0122, 1.713),
    (0.1366, 0.0386, 1.6398),
    (-0.1305, 0.1286, None),
    (-0.0815, 0.0154, 1.53375),  # 10
    (0.1644, 0.1227, None),
    (0.572, 0.0294, 1.6223),
    (-0.1658, 0.0666, None),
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
