"""US2623434A/example-1: camera lens, 5 elements, 17.5 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 17.5 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.1, 1.46, (1.6716, 47.5)),  # 1
    (11.66, 0.1, None),
    (5.41, 1.62, (1.617, 55)),
    (6.51, 0.5, (1.649, 33.8)),
    (3.29, 3.43, None),  # 5
    (0.0, 2.06, None),  # 6: stop
    (-25.76, 0.73, (1.689, 30.9)),
    (15.78, 2.41, (1.6716, 47.5)),
    (-6.51, 14.9107, None),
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
