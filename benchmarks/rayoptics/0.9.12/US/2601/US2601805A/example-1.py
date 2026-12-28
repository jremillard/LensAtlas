"""US2601805A/example-1: camera lens, 6 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 100 / 1.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (85.5, 11.6, (1.7456, 44.6)),  # 1
    (408.3, 1.5, None),
    (40.35, 17.0, (1.62, 60)),
    (156.05, 3.5, (1.621, 36.2)),
    (25.05, 11.0, None),  # 5
    (0.0, 11.0, None),  # 6: stop
    (-36.8, 3.5, (1.689, 30.9)),
    (55, 23.0, (1.7456, 44.6)),
    (-51.5, 1.0, None),
    (123.5, 17.0, (1.7456, 44.6)),  # 10
    (-204.95, 54.71, None),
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
