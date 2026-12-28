"""US2194413A/example-1: camera lens, 6 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.9013, 0.0812, (1.613, 59.3)),  # 1
    (25.04, 0.0065, None),
    (0.4064, 0.1512, (1.613, 59.3)),
    (0.696, 0.0438, (1.6137, 37.2)),
    (0.2657, 0.1021, None),  # 5
    (0.0, 0.09, None),  # 6: stop
    (-0.3047, 0.0438, (1.6468, 33.8)),
    (0.45, 0.1597, (1.6437, 48.3)),
    (-0.4091, 0.002, None),
    (1.746, 0.1015, (1.6437, 48.3)),  # 10
    (-1.001, 0.684, None),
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
