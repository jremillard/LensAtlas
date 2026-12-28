"""US3038380A/example-1: camera lens, 7 elements, 1 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.70887, 0.18589, (1.62041, 60.3)),  # 1
    (-1.83258, 0.03724, (1.50137, 56.5)),
    (0.28631, 0.11142, None),
    (0.95897, 0.23023, (1.7552, 27.5)),
    (2.37442, 0.04494, None),  # 5
    (0.0, 0.10571, None),  # 6: stop
    (-0.53539, 0.07447, (1.6516, 58.4)),
    (-0.21315, 0.02274, (1.72339, 38)),
    (0.95212, 0.12393, (1.66672, 48.4)),
    (-0.42835, 0.00284, None),  # 10
    (-3.01095, 0.06196, (1.69067, 54.9)),
    (-0.6838, 1.1613, None),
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
