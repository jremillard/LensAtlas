"""US4212515A/embodiment-3: microscope objective, 7 elements, 1 mm, NA 0.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.3

ROWS = [  # radius (0 is flat), thickness, index
    (-1.0544, 0.315, 1.68065),  # 1
    (-2.3931, 0.5732, 1.618),
    (-2.1991, 0.0382, None),
    (3.7216, 0.3057, 1.4925),
    (-3.5894, 3.197, None),  # 5
    (2.1415, 0.3189, 1.48656),
    (-1.3626, 0.1172, 1.74077),
    (-6.2374, 0.0102, None),
    (0.9778, 0.2135, 1.48656),
    (8.5516, 0.0115, None),  # 10
    (0.7942, 0.7056, 1.757),
    (0.3806, 0.2356, None),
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
