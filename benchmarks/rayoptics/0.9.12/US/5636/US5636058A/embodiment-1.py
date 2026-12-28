"""US5636058A/embodiment-1: microscope objective, 13 elements, 1.33 mm, NA 0.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 2.527

ROWS = [  # radius (0 is flat), thickness, index
    (-10.19, 2.0, 1.7481),  # 1
    (-3.26, 1.0, 1.58913),
    (4.25, 7.0, None),
    (-146.43, 3.4, 1.67025),
    (5.25, 3.0, 1.78472),  # 5
    (-874.78, 0.5, None),
    (164.01, 4.5, 1.49782),
    (-4.62, 1.1, 1.68893),
    (-16.37, 0.1, None),
    (17.5, 4.8, 1.49782),  # 10
    (-6.68, 1.1, 1.61266),
    (-26.72, 0.1, None),
    (8.06, 5.0, 1.49782),
    (-10.65, 1.0, 1.79504),
    (-704.79, 0.1, None),  # 15
    (9.86, 2.3, 1.43388),
    (235.08, 0.05, None),
    (4.8, 2.0, 1.43388),
    (6.92, 0.05, None),
    (2.38, 2.49, 1.76684),  # 20
    (2.1, 0.4, None),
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
