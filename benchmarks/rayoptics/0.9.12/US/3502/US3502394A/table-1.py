"""US3502394A/table-1: telephoto lens, 5 elements, 1 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.4025, 0.044, (1.50977, 61.9)),  # 1
    (-2.8201, 0.0535, None),
    (-0.74505, 0.01, (1.71736, 29.5)),
    (1.6033, 0.001, None),
    (0.28222, 0.035, (1.48749, 70)),  # 5
    (3.4511, 0.2733, None),
    (0.0, 0.0967, None),  # 7: stop
    (-0.1255, 0.005, (1.72916, 54.8)),
    (0.70126, 0.00876, None),
    (0.408, 0.01, (1.762, 40.3)),  # 10
    (-0.29247, 0.2495, None),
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
