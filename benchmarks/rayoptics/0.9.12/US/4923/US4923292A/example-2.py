"""US4923292A/example-2: camera lens, 8 elements, 50.01 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 50.01 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (61.748, 1.5, (1.62012, 49.6)),  # 1
    (28.608, 14.34, None),
    (26.525, 4.94, (1.6968, 55.5)),
    (197.685, 7.57, None),
    (18.425, 3.79, (1.5927, 35.3)),  # 5
    (13.55, 7.0, None),
    (0.0, 5.06, None),  # 7: stop
    (-12.947, 1.3, (1.69895, 30.1)),
    (129.576, 5.05, (1.6968, 55.5)),
    (-17.827, 0.05, None),  # 10
    (67.312, 3.68, (1.79952, 42.2)),
    (-59.77, 0.65, None),
    (125.474, 1.3, (1.6935, 53.2)),
    (34.56, 3.72, None),
    (171.423, 3.0, (1.60323, 42.3)),  # 15
    (-90, 38.0237, None),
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
