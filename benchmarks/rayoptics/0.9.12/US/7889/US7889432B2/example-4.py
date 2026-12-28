"""US7889432B2/example-4: microscope objective, 15 elements, 5 mm, NA 1.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 11

ROWS = [  # radius (0 is flat), thickness, index
    (9.66837, 5.3162, 1.623741),  # 1
    (-16.39243, 4.07026, 1.603001),
    (6.01874, 3.70962, None),
    (-4.80935, 4.02871, 1.729157),
    (25.45622, 4.48166, 1.49782),  # 5
    (-6.87276, 0.10009, None),
    (-108.89642, 0.82118, 1.816),
    (52.38293, 5.63124, 1.433852),
    (-7.04219, 1.24092, 1.816),
    (-14.35077, 0.10004, None),  # 10
    (17.45342, 7.21342, 1.433852),
    (-11.843, 1.32984, 1.6968),
    (61.40744, 6.38679, 1.49782),
    (-14.49814, 0.1, None),
    (10.48606, 6.14763, 1.433852),  # 15
    (-18.08764, 0.80887, 1.83481),
    (46.75812, 0.10069, None),
    (11.98507, 2.9328, 1.64),
    (226.2951, 0.1, None),
    (4.97287, 4.5, 1.83481),  # 20
    (2.89879, 1.0, 1.458504),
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
