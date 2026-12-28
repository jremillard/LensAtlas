"""US4338001A/embodiment-2: telephoto lens, 5 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (55.012, 6.389, (1.50032, 81.9)),  # 1
    (-78.244, 1.167, None),
    (-76.698, 2.056, (1.7495, 35)),
    (207.222, 3.5, None),
    (43.208, 5.111, (1.65844, 50.8)),  # 5
    (133.333, 32.28, None),
    (0.0, 18.22, None),  # 7: stop
    (-19.722, 1.0, (1.51454, 54.6)),
    (-305.556, 0.278, None),
    (122.222, 2.778, (1.79668, 45.4)),  # 10
    (-90.107, 22.9227, None),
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
