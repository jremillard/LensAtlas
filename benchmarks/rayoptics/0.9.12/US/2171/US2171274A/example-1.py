"""US2171274A/example-1: telephoto lens, 5 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 100 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (26.057, 4.55, (1.55226, 63.3)),  # 1
    (0.0, 8.61, None),
    (0.0, 9.0, None),  # 3: stop
    (-25.924, 1.8, (1.56735, 42.8)),
    (9.077, 7.37, (1.5891, 61.3)),  # 5
    (-24.582, 5.21, (1.59667, 39.1)),
    (18.515, 7.98, None),
    (39.119, 2.46, (1.67165, 32.3)),
    (-53.602, 51.1748, None),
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
