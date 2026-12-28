"""US4505553A/embodiment-3: microscope objective, 11 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.124968

ROWS = [  # radius (0 is flat), thickness, index
    (-2.3317, 0.9809, 1.752),  # 1
    (2.166, 1.0563, 1.84666),
    (-16.0934, 1.1483, None),
    (117.5136, 0.4695, 1.71852),
    (2.8496, 2.6153, 1.43389),  # 5
    (-6.7604, 0.0587, None),
    (10.3999, 0.5869, 1.6935),
    (4.9619, 1.5519, 1.497),
    (-9.4942, 0.0587, None),
    (4.0711, 2.4354, 1.43389),  # 10
    (-4.001, 0.7042, 1.6445),
    (3.0068, 2.1977, 1.617),
    (-6.7936, 0.0587, None),
    (2.3535, 1.2046, 1.497),
    (4.4131, 0.0411, None),  # 15
    (1.0586, 1.2105, 1.60311),
    (0.8346, 0.3286, None),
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
