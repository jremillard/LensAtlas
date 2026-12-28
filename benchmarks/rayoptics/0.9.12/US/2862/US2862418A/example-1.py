"""US2862418A/example-1: telephoto lens, 8 elements, 1 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4  # the stop is behind it, no result depends on that
EPD = 1 / 3.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.2071, 0.1717, (1.72, 29.2)),  # 1
    (-6.2025, 0.0145, None),
    (0.0, 0.1048, (1.5838, 46)),
    (0.4104, 0.9371, None),  # 4: stop
    (-2.1771, 0.0566, (1.7, 30.1)),  # 5
    (0.9303, 0.2053, (1.7, 47.8)),
    (-0.8306, 1.0399, None),
    (3.9984, 0.1234, (1.617, 55)),
    (-1.1306, 0.0747, (1.72, 29.2)),
    (-2.2932, 0.0073, None),  # 10
    (1.5435, 0.1234, (1.617, 55)),
    (-4.77, 0.0747, (1.72, 29.2)),
    (3.5972, 1.027, None),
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
