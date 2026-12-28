"""US5978147A/example-1: microscope objective, 13 elements, 2 mm, NA 1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.2

ROWS = [  # radius (0 is flat), thickness, index
    (12.6101, 1.75, 1.57501),  # 1
    (-63.011, 6.9, None),
    (-136.255, 1.0, 1.51823),
    (2.4297, 1.95, None),
    (-2.8018, 7.65, 1.52682),  # 5
    (29.51, 4.1, 1.49782),
    (-8.2497, 2.0, None),
    (28.095, 4.35, 1.43385),
    (-10.7507, 0.9, 1.61266),
    (14.7404, 4.85, 1.43385),  # 10
    (-21.1997, 0.2, None),
    (15.3747, 7.2, 1.43385),
    (-11.8003, 0.9, 1.52682),
    (849.83, 0.15, None),
    (16.2608, 3.55, 1.49782),  # 15
    (-81.535, 0.15, None),
    (8.2704, 3.1, 1.49782),
    (17.0995, 0.1, None),
    (4.6102, 2.8, 1.49782),
    (5.4502, 0.1, None),  # 20
    (2.4297, 2.65, 1.51823),
    (0.0, 0.24, 1.51536),
    (0.0, 0.17, 1.52216),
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
out["bf"] = float(lens.bfl)
print(json.dumps(out))
