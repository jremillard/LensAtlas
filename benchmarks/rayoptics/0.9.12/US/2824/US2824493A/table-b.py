"""US2824493A/table-b: camera lens, 9 elements, 161.7 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # the stop is behind it, no result depends on that
EPD = 161.7 / 4.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (105.43, 14.08, (1.62041, 60.3)),  # 1
    (336.81, 0.21, None),
    (107.61, 19.06, (1.62041, 60.3)),
    (-374.06, 4.22, (1.76182, 26.5)),
    (262.27, 0.21, None),  # 5
    (52.1, 23.0, (1.62041, 60.3)),
    (31.02, 15.83, None),
    (131.98, 4.81, (1.69347, 53.5)),
    (28.47, 7.7, (1.53172, 48.9)),
    (125.71, 14.77, None),  # 10: stop
    (-30.2, 3.17, (1.6398, 34.6)),
    (90.18, 11.88, (1.65844, 50.8)),
    (-41.87, 0.21, None),
    (2359.37, 5.25, (1.74472, 44.7)),
    (-77.24, 72.2, None),  # 15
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
