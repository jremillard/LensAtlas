"""US5757555A/embodiment-1: camera lens, 10 elements, 294 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 294 / 4.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (102.6704, 4.0, (1.79631, 40.9)),  # 1
    (77.3892, 11.0, (1.49782, 82.52)),
    (865.8373, 65.6, None),
    (54.8552, 2.9, (1.79631, 40.9)),
    (37.743, 12.7, (1.49782, 82.52)),  # 5
    (759.906, 29.37081, None),
    (-126.4606, 2.0, (1.796681, 45.37)),
    (85.4096, 2.0, None),
    (6541.5971, 6.0, (1.80384, 33.89)),
    (-31.9679, 2.0, (1.64, 60.03)),  # 10
    (63.7048, 12.24393, None),
    (0.0, 1.5, None),  # 12: stop
    (333.3759, 4.5, (1.48749, 70.41)),
    (-103.058, 3.0, None),
    (-33.1342, 3.0, (1.79504, 28.56)),  # 15
    (-45.906, 2.9, None),
    (-171.2558, 5.0, (1.48749, 70.41)),
    (-42.4103, 113.37196, None),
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
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
