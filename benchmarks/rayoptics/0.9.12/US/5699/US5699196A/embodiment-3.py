"""US5699196A/embodiment-3: microscope objective, 9 elements, 1 mm, NA 0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.5

ROWS = [  # radius (0 is flat), thickness, index
    (-1.7243, 0.4, 1.48749),  # 1
    (2.3173, 0.7899, 1.54739),
    (-2.9839, 6.4004, None),
    (8.0614, 0.3, 1.57501),
    (2.2345, 1.16, 1.43388),  # 5
    (-1.6947, 0.4, 1.60342),
    (-9.0041, 0.02, None),
    (3.5237, 0.6487, 1.49782),
    (-5.7762, 0.02, None),
    (1.3133, 1.0138, 1.43388),  # 10
    (-3.532, 0.2, 1.50137),
    (2.519, 0.03, None),
    (0.6827, 0.6401, 1.77072),
    (0.4693, 0.2383, None),
    (0.0, 0.17, 1.52216),  # 15
    (0.0, -0.08933, None),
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
