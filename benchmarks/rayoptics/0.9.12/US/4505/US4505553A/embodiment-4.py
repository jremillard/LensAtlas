"""US4505553A/embodiment-4: microscope objective, 11 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.124999

ROWS = [  # radius (0 is flat), thickness, index
    (-2.5562, 2.3374, 1.6485),  # 1
    (2.2392, 1.3103, 1.74),
    (-12.2943, 0.1489, None),
    (-13.0934, 1.0542, 1.6968),
    (3.0616, 2.8059, 1.43389),  # 5
    (-2.3749, 0.5837, 1.64769),
    (-4.3154, 0.3693, None),
    (15.312, 1.1912, 1.43389),
    (-8.4523, 0.0596, None),
    (5.4721, 2.7397, 1.43389),  # 10
    (-3.2437, 0.6552, 1.65412),
    (3.9515, 2.1858, 1.6583),
    (-5.2616, 0.268, None),
    (4.08, 1.3763, 1.497),
    (7.1435, 0.0483, None),  # 15
    (1.055, 1.2691, 1.60311),
    (0.8641, 0.2734, None),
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
