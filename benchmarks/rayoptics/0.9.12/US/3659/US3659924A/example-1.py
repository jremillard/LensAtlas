"""US3659924A/example-1: microscope objective, 8 elements, 1.828 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.828 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-4.566, 1.2, (1.6171, 53.9)),  # 1: stop
    (0.0, 3.08, (1.80784, 40.74)),
    (-7.3, 12.74, None),
    (21.853, 3.28, (1.48651, 84.46)),
    (-4.996, 1.2, (1.80491, 25.42)),  # 5
    (4.2, 3.32, (1.78833, 50.47)),
    (-13.456, 0.3, None),
    (4.874, 2.788, (1.8805, 41.01)),
    (11.94, 0.02, None),
    (1.571, 1.5, (1.8805, 41.01)),  # 10
    (1.239, 0.5, (1.517, 64.54)),
    (0.0, 0.2109, None),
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
