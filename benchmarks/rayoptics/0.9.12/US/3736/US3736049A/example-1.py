"""US3736049A/example-1: camera lens, 9 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 100 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (227.238, 11.189, (1.62299, 58.1)),  # 1
    (76.224, 22.727, None),
    (237.762, 16.434, (1.744, 44.9)),
    (5956.748, 0.35, None),
    (213.252, 6.993, (1.62299, 58.1)),  # 5
    (63.986, 38.461, None),
    (117.098, 23.427, (1.7725, 49.5)),
    (-134.266, 15.743, (1.5168, 64.2)),
    (321.241, 5.245, None),
    (297.203, 17.483, (1.5168, 64.2)),  # 10
    (-106.388, 1.597, None),
    (0.0, 18.683, None),  # 12: stop
    (-67.133, 18.881, (1.7847, 26.1)),
    (253.497, 4.895, None),
    (-244.755, 11.888, (1.74443, 47.9)),  # 15
    (-76.923, 0.35, None),
    (875.524, 12.238, (1.713, 53.9)),
    (-127.295, 136.1, None),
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
