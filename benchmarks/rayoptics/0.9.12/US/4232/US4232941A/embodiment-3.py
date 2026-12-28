"""US4232941A/embodiment-3: microscope objective, 10 elements, 1 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.8

ROWS = [  # radius (0 is flat), thickness, index
    (1.6404, 0.0934, 1.6134),  # 1
    (0.7013, 0.2818, 1.43389),
    (-0.9256, 0.1942, 1.6134),
    (-3.4302, 0.0048, None),
    (0.5082, 0.1251, 1.6393),  # 5
    (2.9619, 0.052, None),
    (0.3457, 0.1101, 1.497),
    (-2.9619, 0.1619, 1.6134),
    (0.1766, 0.2453, None),
    (-0.1871, 0.1755, 1.74),  # 10
    (0.8253, 0.1176, 1.43389),
    (-0.2822, 0.0048, None),
    (0.624, 0.0703, 1.497),
    (-0.558, 0.0048, None),
    (0.3149, 0.2882, 1.78472),  # 15
    (0.3679, 0.0988, None),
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
