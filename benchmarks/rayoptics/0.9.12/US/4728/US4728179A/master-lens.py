"""US4728179A/master-lens: camera lens, 6 elements, 51.84 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 51.84 / 1.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (33.79, 4.5, (1.78472, 25.68)),  # 1
    (130.283, 0.15, None),
    (21.458, 6.59, (1.60311, 60.7)),
    (349.306, 1.3, (1.78472, 25.71)),
    (14.989, 6.97, None),  # 5
    (0.0, 6.03, None),  # 6: stop
    (-15.134, 1.65, (1.72825, 28.46)),
    (-490.538, 5.6, (1.8061, 40.95)),
    (-20.316, 0.15, None),
    (246.577, 3.23, (1.8061, 40.95)),  # 10
    (-48.685, 37.8561, None),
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
