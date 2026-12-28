"""US4666256A/embodiment-1: microscope objective, 12 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.8671, 0.758, (1.72825, 28.3)),  # 1: stop
    (-1.7331, 1.082, (1.713, 54)),
    (1.4057, 2.975, None),
    (-3.0702, 0.9475, (1.713, 54)),
    (-1.5694, 0.2274, (1.71736, 29.5)),  # 5
    (142.5109, 0.9664, (1.49782, 82.3)),
    (-2.5017, 1.137, None),
    (15.9184, 0.3411, (1.62041, 60.3)),
    (2.8716, 1.8191, (1.43388, 95.6)),
    (-2.8716, 0.2842, (1.6968, 55.6)),  # 10
    (-6.5565, 1.857, None),
    (6.4804, 2.0465, (1.43388, 95.6)),
    (-3.6523, 0.5685, (1.75692, 31.7)),
    (-5.6203, 0.0379, None),
    (4.5072, 0.8527, (1.49782, 82.3)),  # 15
    (-24.7522, 0.0758, None),
    (1.9995, 0.9475, (1.713, 54)),
    (2.831, 1.6683, None),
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
