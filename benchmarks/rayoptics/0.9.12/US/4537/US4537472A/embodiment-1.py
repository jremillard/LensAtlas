"""US4537472A/embodiment-1: microscope objective, 13 elements, 1 mm, NA 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 2.8

ROWS = [  # radius (0 is flat), thickness, index
    (2.162, 1.259, 1.7495),  # 1
    (-3.806, 0.715, 1.81554),
    (1.265, 0.787, None),
    (-1.141, 1.431, 1.52682),
    (4.982, 1.538, 1.497),  # 5
    (-2.302, 0.036, None),
    (-3690.551, 0.422, 1.52682),
    (2.655, 2.504, 1.43389),
    (-2.65, 0.501, 1.6134),
    (-5.511, 0.043, None),  # 10
    (3.777, 2.396, 1.43389),
    (-3.772, 0.54, 1.65412),
    (2.834, 2.146, 1.6583),
    (-8.517, 0.036, None),
    (2.21, 1.073, 1.617),  # 15
    (4.049, 0.029, None),
    (1.222, 1.334, 1.883),
    (0.625, 0.211, 1.51633),
    (0.0, 0.0465, 1.515),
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
