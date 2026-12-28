"""US2325275A/example-1: wide-angle lens, 5 elements, 100 mm, f/6.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 6.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.44, 4.4, (1.6109, 57.2)),  # 1
    (19.72, 0.8, None),
    (21.1, 1.97, (1.6109, 57.2)),
    (25.1, 0.95, None),
    (13.08, 0.69, (1.72, 29.3)),  # 5
    (10.87, 7.4, None),
    (0.0, 8.74, None),  # 7: stop
    (-10.87, 0.65, (1.72, 29.3)),
    (-13.14, 1.51, None),
    (-26.34, 7.87, (1.6109, 57.2)),  # 10
    (-18.04, 79.8477, None),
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
