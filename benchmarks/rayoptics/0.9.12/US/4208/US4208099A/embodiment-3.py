"""US4208099A/embodiment-3: microscope objective, 8 elements, 1 mm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.4

ROWS = [  # radius (0 is flat), thickness, index
    (-1.1849, 0.3432, 1.61484),  # 1
    (-6.4511, 0.945, 1.72342),
    (-1.9127, 3.9883, None),
    (3.4057, 0.6328, 1.4925),
    (-2.234, 0.2434, 1.80518),  # 5
    (276.8809, 0.0341, None),
    (2.6818, 0.8951, 1.4925),
    (-1.7252, 0.2779, 1.5213),
    (38.5954, 0.0243, None),
    (1.6253, 0.6459, 1.4925),  # 10
    (14.0057, 0.0243, None),
    (1.0096, 1.0492, 1.78472),
    (0.5898, 0.1638, None),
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
