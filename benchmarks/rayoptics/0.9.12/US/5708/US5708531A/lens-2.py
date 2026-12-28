"""US5708531A/lens-2: microscope objective, 7 elements, 1 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.8

ROWS = [  # radius (0 is flat), thickness, index
    (1.414, 0.26, 1.43388),  # 1
    (-0.993, 0.07, None),
    (-0.89, 0.11, 1.58267),
    (-1.29, 0.13, 1.61266),
    (-2.448, 1.37, None),  # 5
    (0.801, 0.21, 1.49782),
    (-1.323, 0.07, 1.62004),
    (-2.461, 0.1, None),
    (0.438, 0.32, 1.49782),
    (-0.774, 0.16, 1.59507),  # 10
    (0.284, 0.02, None),
    (0.0, 0.03, 1.45847),
    (0.0, -0.08157, None),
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
