"""US2671380A/example-1: camera lens, 8 elements, 1 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1 / 3.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.5108, 0.0493, (1.613, 57.3)),  # 1
    (1.217, 0.0041, None),
    (0.2453, 0.1297, (1.516, 64)),
    (0.1672, 0.0616, None),
    (0.0, 0.0205, (1.596, 39.2)),  # 5
    (0.1416, 0.0534, (1.613, 58.6)),
    (0.0, 0.02317, None),
    (0.0, 0.03023, None),  # 8: stop
    (0.0, 0.0493, (1.613, 58.6)),
    (-0.2415, 0.0246, (1.596, 39.2)),  # 10
    (0.0, 0.0657, None),
    (-0.1871, 0.0848, (1.516, 64)),
    (-0.2253, 0.0144, None),
    (-3.7296, 0.0534, (1.606, 43.9)),
    (-0.5852, 0.606, None),  # 15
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
