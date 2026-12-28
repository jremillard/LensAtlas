"""US3023671A/example-2: camera lens, 7 elements, 1 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.539, 0.025, (1.62, 36.3)),  # 1
    (0.365, 0.161, (1.6779, 55.52)),
    (1.324, 0.003, None),
    (0.34, 0.078, (1.60323, 42.5)),
    (0.676, 0.021, (1.62004, 36.3)),  # 5
    (0.243, 0.082, None),
    (0.0, 0.08, None),  # 7: stop
    (-0.321, 0.022, (1.6364, 35.4)),
    (0.77, 0.125, (1.6935, 53.5)),
    (-0.468, 0.003, None),  # 10
    (3.573, 0.053, (1.744, 44.9)),
    (-1.054, 0.6413, None),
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
