"""US2532752A/example-1: camera lens, 6 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.536, 0.081, (1.657, 51.2)),  # 1
    (1.324, 0.002, None),
    (0.324, 0.1, (1.657, 51.2)),
    (1.295, 0.035, (1.649, 33.8)),
    (0.217, 0.1102, None),  # 5
    (0.0, 0.1978, None),  # 6: stop
    (-0.272, 0.018, (1.617, 36.6)),
    (1.079, 0.1, (1.657, 51.2)),
    (-0.341, 0.002, None),
    (6.473, 0.064, (1.67, 47.2)),  # 10
    (-0.806, 0.6035, None),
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
