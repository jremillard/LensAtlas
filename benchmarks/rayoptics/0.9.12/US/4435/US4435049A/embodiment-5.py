"""US4435049A/embodiment-5: camera lens, 7 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.6436, 0.0744, (1.617, 62.8)),  # 1
    (3.4873, 0.0011, None),
    (0.4708, 0.0601, (1.497, 81.6)),
    (0.9042, 0.0041, None),
    (0.3847, 0.1171, (1.6425, 58.4)),  # 5
    (0.4385, 0.0393, None),
    (0.7168, 0.0231, (1.7618, 26.5)),
    (0.2326, 0.1414, None),
    (0.0, 0.0656, None),  # 9: stop
    (-0.3592, 0.0455, (1.5814, 40.8)),  # 10
    (0.5959, 0.075, (1.72, 42)),
    (-0.538, 0.006, None),
    (1.8088, 0.0582, (1.6968, 55.5)),
    (-1.097, 0.4491, None),
]


def build():
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
print(json.dumps(out))
