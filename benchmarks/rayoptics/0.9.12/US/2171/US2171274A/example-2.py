"""US2171274A/example-2: camera lens, 6 elements, 100 mm, f/6.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 656.2725  # nm
STOP = 8
EPD = 100 / 6.3

ROWS = [  # radius (0 is flat), thickness, index at the wavelength
    (25.02, 5.23, 1.56696),  # 1
    (-31.35, 1.18, 1.62064),
    (-321.15, 0.0, None),
    (22.85, 1.31, 1.61769),
    (32.88, 7.83, None),  # 5
    (-296.5, 2.16, 1.66596),
    (16.58, 2.32, None),
    (0.0, 15.97, None),  # 8: stop
    (40.6, 3.26, 1.4649),
    (-32.5, 0.66, 1.66798),  # 10
    (-222.7, 45.1256, None),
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
        sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
print(json.dumps(out))
