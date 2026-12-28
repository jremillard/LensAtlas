"""US4322136A/example-1: microscope objective, 7 elements, 1 mm, NA 0.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.6

ROWS = [  # radius (0 is flat), thickness, index
    (0.646, 0.165, 1.729),  # 1
    (-15.702, 0.011, None),
    (0.376, 0.17, 1.493),
    (-3.22, 0.122, 1.719),
    (0.199, 0.131, None),  # 5
    (-0.274, 0.312, 1.74),
    (1.431, 0.149, 1.493),
    (-0.467, 0.011, None),
    (9.262, 0.091, 1.804),
    (-1.483, 0.011, None),  # 10
    (0.618, 0.201, 1.773),
    (-5.203, 0.356, None),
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
