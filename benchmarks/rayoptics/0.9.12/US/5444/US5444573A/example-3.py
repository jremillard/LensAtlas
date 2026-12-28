"""US5444573A/example-3: microscope objective, 10 elements, 4.5 mm, NA 0.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 7.65

ROWS = [  # radius (0 is flat), thickness, index
    (-6.4252, 1.25, 1.51821),  # 1
    (0.0, 2.5, 1.59551),
    (-8.653, 15.9842, None),
    (-30.3289, 1.0, 1.52682),
    (7.2959, 5.06, 1.43389),  # 5
    (-6.9882, 1.15, 1.6134),
    (-16.2512, 1.0, None),
    (15.6299, 3.5, 1.497),
    (-11.4045, 1.1, 1.52682),
    (6.562, 5.3, 1.497),  # 10
    (-22.6787, 0.13, None),
    (6.5062, 2.95, 1.497),
    (30.0755, 0.11, None),
    (3.6306, 4.8656, 1.51633),
    (1.8469, 0.5218, None),  # 15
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
