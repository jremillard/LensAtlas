"""US7046451B2/example-2: microscope objective, 17 elements, 2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 2 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.282, 3.3, (1.84666, 23.8)),  # 1: stop
    (-8.775, 2.0, (1.755, 52.3)),
    (4.235, 3.0, None),
    (-4.005, 2.5, (1.7725, 49.6)),
    (33.082, 5.0, (1.49782, 82.5)),  # 5
    (-6.568, 0.2, None),
    (-19.497, 0.9, (1.60311, 60.6)),
    (23.203, 6.0, (1.43385, 95.2)),
    (-8.972, 1.2, (1.8044, 39.6)),
    (-12.026, 0.2, None),  # 10
    (18.121, 8.3, (1.43385, 95.2)),
    (-11.663, 1.0, (1.72047, 34.7)),
    (-40.318, 1.14, None),
    (17.837, 7.3, (1.43385, 95.2)),
    (-24.361, 1.0, (1.75692, 31.6)),  # 15
    (123.237, 2.7, (1.56907, 71.3)),
    (-232.841, 0.15, None),
    (20.805, 7.5, (1.56907, 71.3)),
    (-16.559, 1.0, (1.65412, 39.7)),
    (-255.173, 0.1, None),  # 20
    (9.799, 4.3, (1.5924, 68.3)),
    (38.362, 0.15, None),
    (3.939, 3.95, (2.0033, 28.3)),
    (2.322, 0.93, (1.51742, 52.3)),
    (0.0, 0.1976, None),  # 25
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
