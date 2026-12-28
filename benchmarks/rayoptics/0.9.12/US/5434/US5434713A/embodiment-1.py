"""US5434713A/embodiment-1: fisheye lens, 8 elements, 15.669 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 15.669 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (69.258, 1.7, (1.64, 60)),  # 1
    (15.165, 10.25, None),
    (130.505, 1.7, (1.62041, 60.1)),
    (14.794, 4.0, None),
    (32.412, 8.0, (1.62588, 35.7)),  # 5
    (-15.298, 9.0, (1.79668, 45.4)),
    (-38.75, 7.0, None),
    (0.0, 3.9883, None),  # 8: stop
    (-81.004, 1.2, (1.58144, 40.8)),
    (24.002, 5.0, (1.51823, 58.9)),  # 10
    (-20.609, 0.1, None),
    (46.733, 5.5, (1.5186, 70)),
    (-19.219, 1.3, (1.7847, 26.1)),
    (-40.706, 0.88, None),
    (0.0, 1.2, (1.5168, 64.1)),  # 15
    (0.0, 38.5974, None),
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
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
