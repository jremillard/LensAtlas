"""US3018688A/example-1: camera lens, 4 elements, 100 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6  # the stop is behind it, no result depends on that
EPD = 100 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (45.62, 8.26, (1.517, 64.5)),  # 1
    (-272.37, 0.47, None),
    (29.86, 7.32, (1.541, 59.9)),
    (37.94, 6.22, None),
    (-239.42, 1.85, (1.649, 33.8)),  # 5
    (26.74, 26.96, None),  # 6: stop
    (97.08, 6.69, (1.541, 59.9)),
    (-59.96, 60.61, None),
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
