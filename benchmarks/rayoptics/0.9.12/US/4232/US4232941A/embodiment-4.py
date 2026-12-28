"""US4232941A/embodiment-4: microscope objective, 10 elements, 1 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.8

ROWS = [  # radius (0 is flat), thickness, index
    (1.8259, 0.0976, 1.6134),  # 1
    (0.8299, 0.2815, 1.43389),
    (-0.8986, 0.1903, 1.6134),
    (-3.253, 0.0047, None),
    (0.5407, 0.1334, 1.6393),  # 5
    (3.036, 0.0654, None),
    (0.3677, 0.1213, 1.497),
    (-3.1662, 0.172, 1.6134),
    (0.1799, 0.2347, None),
    (-0.1889, 0.1889, 1.74),  # 10
    (0.9889, 0.1168, 1.43389),
    (-0.2833, 0.0047, None),
    (0.6625, 0.0698, 1.618),
    (-0.7427, 0.0047, None),
    (0.3474, 0.27, 1.834),  # 15
    (0.4015, 0.1316, None),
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
