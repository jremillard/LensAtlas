"""US2849918A/example-1: camera lens, 6 elements, 1 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 3.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.724739, 0.22496, (1.47069, 67.2)),  # 1
    (0.301266, 0.09982, None),
    (0.618629, 0.17491, (1.744, 44.7)),
    (-0.618629, 0.08731, (1.53256, 46)),
    (0.886507, 0.05123, None),  # 5
    (0.0, 0.05002, None),  # 6: stop
    (-0.491383, 0.02503, (1.72151, 29.3)),
    (0.528048, 0.15358, (1.66672, 48.4)),
    (-0.520511, 0.00284, None),
    (-1.92832, 0.06257, (1.744, 44.7)),  # 10
    (-0.584018, 1.0061, None),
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
