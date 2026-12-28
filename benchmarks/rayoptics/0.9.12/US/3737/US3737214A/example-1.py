"""US3737214A/example-1: fisheye lens, 12 elements, 6.3 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 6.3 / 2.8

ROWS = [  # radius (0 is flat), thickness, index
    (143.47, 7.0, 1.5168),  # 1
    (52.5, 28.0, None),
    (76.4, 3.8, 1.5168),
    (31.521, 21.8, None),
    (150, 3.0, 1.5168),  # 5
    (17.1, 16.5, None),
    (-60, 7.0, 1.62041),
    (22.625, 0.6, None),
    (23.9, 12.6, 1.72825),
    (78.988, 25.0, None),  # 10
    (0.0, 1.8, 1.51823),
    (0.0, 2.8, None),
    (278.333, 3.0, 1.64831),
    (-185.42, 0.1, None),
    (52.03, 7.0, 1.53375),  # 15
    (-28.5, 2.0, 1.7725),
    (-77, 4.6, None),
    (0.0, 8.4, None),  # 18: stop
    (45, 8.0, 1.51823),
    (-14.4, 0.6, 1.79631),  # 20
    (-34.5, 0.1, None),
    (-110, 1.0, 1.71736),
    (35, 3.5, 1.5168),
    (-25.763, 37.657, None),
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
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
