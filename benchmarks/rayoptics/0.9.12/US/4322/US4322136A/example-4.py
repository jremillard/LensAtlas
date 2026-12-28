"""US4322136A/example-4: microscope objective, 8 elements, 1 mm, NA 0.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.6

ROWS = [  # radius (0 is flat), thickness, index
    (0.702, 0.144, 1.623),  # 1
    (-10.967, 0.011, None),
    (0.417, 0.205, 1.434),
    (-3.761, 0.107, 1.645),
    (0.239, 0.207, None),  # 5
    (-0.323, 0.3, 1.785),
    (-3.59, 0.278, 1.517),
    (-0.606, 0.011, None),
    (1.878, 0.164, 1.497),
    (-1.039, 0.011, None),  # 10
    (0.99, 0.161, 1.497),
    (49.84, 0.011, None),
    (0.627, 0.192, 1.804),
    (0.729, 0.36907, None),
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
