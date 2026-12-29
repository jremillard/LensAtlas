"""US2600207A/example-3: camera lens, 8 elements, 1 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.7169, 0.19, (1.7183, 48.1)),  # 1
    (-1.6207, 0.05, (1.5784, 41.2)),
    (1.4925, 0.002, None),
    (0.3021, 0.1012, (1.6155, 55.6)),
    (0.7169, 0.03, (1.7009, 30.2)),  # 5
    (0.227, 0.0694, None),
    (0.0, 0.0694, None),  # 7: stop
    (-0.286, 0.03, (1.6993, 41.4)),
    (-1.1751, 0.074, (1.6126, 59.3)),
    (-0.3484, 0.002, None),  # 10
    (3.2154, 0.04, (1.5784, 41.2)),
    (0.5556, 0.15, (1.7183, 48.1)),
    (-0.9311, 0.5671, None),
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
