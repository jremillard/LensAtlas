"""US2601594A/example-1: camera lens, 6 elements, 1 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.2421, 0.06, (1.657, 50.8)),  # 1
    (0.5507, 0.035, None),
    (0.5, 0.03, (1.6258, 35.7)),
    (0.1692, 0.029, None),
    (0.2857, 0.03, (1.691, 54.8)),  # 5
    (0.4425, 0.03, None),
    (0.0, 0.03, None),  # 7: stop
    (-0.7143, 0.03, (1.691, 54.8)),
    (-0.3788, 0.032, None),
    (-0.1953, 0.03, (1.6205, 36.2)),  # 10
    (-0.8368, 0.03, None),
    (-0.9091, 0.05, (1.657, 50.8)),
    (-0.2421, 0.7815, None),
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
