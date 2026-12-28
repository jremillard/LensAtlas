"""US5257137A/embodiment-1: camera lens, 9 elements, 51.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 51.6 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 10.0, (1.5168, 64.1)),  # 1
    (0.0, 43.0605, None),
    (35.336, 3.5, (1.76684, 46.8)),
    (17.014, 9.0, None),
    (31.805, 3.5, (1.80518, 25.4)),  # 5
    (71.705, 0.1, None),
    (36.369, 5.0, (1.79668, 45.4)),
    (-72.941, 2.0, (1.71736, 29.5)),
    (32.415, 6.14, None),
    (0.0, 2.7, None),  # 10: stop
    (-55.01, 2.5, (1.86074, 23)),
    (71.364, 0.7, None),
    (222.194, 7.3, (1.79668, 45.4)),
    (-24.641, 0.1, None),
    (35.473, 3.5, (1.79631, 40.9)),  # 15
    (55.18, 4.4407, None),
    (259.906, 6.0, (1.60717, 40.3)),
    (-33.23, 1.7, None),
    (-31.796, 2.0, (1.79668, 45.4)),
    (664.6, 45.047, None),  # 20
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
