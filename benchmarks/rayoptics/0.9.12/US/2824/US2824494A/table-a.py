"""US2824494A/table-a: camera lens, 6 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 100 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (54.83, 6.71, (1.67003, 47.2)),  # 1
    (156.25, 1.27, None),
    (39.67, 8.93, (1.69347, 53.5)),
    (168.32, 3.52, (1.66446, 35.9)),
    (25.89, 10.21, None),  # 5
    (0.0, 11.0, None),  # 6: stop
    (-30.2, 3.17, (1.6398, 34.6)),
    (90.18, 11.88, (1.65844, 50.8)),
    (-41.87, 0.21, None),
    (2359.37, 5.25, (1.74472, 44.7)),  # 10
    (-77.24, 72.4, None),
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
