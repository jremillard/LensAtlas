"""US5699196A/embodiment-1: microscope objective, 9 elements, 1 mm, NA 0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.5

ROWS = [  # radius (0 is flat), thickness, index
    (-1.7674, 0.36, 1.48749),  # 1
    (2.1879, 0.9513, 1.53172),
    (-3.2047, 6.0004, None),
    (5.4989, 0.3, 1.60342),
    (2.5108, 1.1201, 1.43425),  # 5
    (-2.248, 0.3, 1.68893),
    (-7.8889, 0.046, None),
    (5.8612, 0.7226, 1.49782),
    (-5.9502, 0.315, None),
    (1.3435, 1.0953, 1.43425),  # 10
    (-3.3217, 0.2, 1.51823),
    (3.0257, 0.036, None),
    (0.672, 0.6664, 1.77072),
    (0.4501, 0.218, None),
    (0.0, 0.17, 1.52216),  # 15
    (0.0, -0.08932, None),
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
