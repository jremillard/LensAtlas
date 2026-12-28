"""US4260223A/embodiment-1: camera lens, 6 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (93.082, 6.818, (1.77279, 49.4)),  # 1
    (-1091.818, 0.182, None),
    (34.545, 6.818, (1.713, 53.9)),
    (57.109, 1.909, None),
    (163.636, 1.909, (1.61293, 36.9)),  # 5
    (29.252, 7.484, None),
    (0.0, 5.817, None),  # 7: stop
    (-40.555, 1.909, (1.69895, 30)),
    (545.455, 14.636, (1.74443, 49.4)),
    (-45.455, 0.182, None),  # 10
    (345.538, 6.818, (1.79668, 45.4)),
    (-225.162, 77.1934, None),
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
