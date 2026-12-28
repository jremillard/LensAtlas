"""US3925910A/example-2: microscope objective, 9 elements, 10.26 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8.208

ROWS = [  # radius (0 is flat), thickness, index
    (-7.1, 4.27, 1.58144),  # 1
    (-10.15, 7.0, None),
    (18.95, 3.3, 1.48656),
    (-16.96, 0.25, None),
    (6.11, 4.05, 1.48656),  # 5
    (-23.38, 0.99, 1.57309),
    (3.71, 3.2, None),
    (-4.29, 3.07, 1.6393),
    (9.58, 3.46, 1.618),
    (-7.85, 0.37, None),  # 10
    (11.28, 2.33, 1.48656),
    (-12.17, 1.02, 1.54869),
    (-26.22, 0.15, None),
    (5.1, 2.21, 1.56384),
    (8.33, 5.3, None),  # 15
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
