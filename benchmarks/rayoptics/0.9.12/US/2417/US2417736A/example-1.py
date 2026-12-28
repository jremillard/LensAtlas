"""US2417736A/example-1: camera lens, 5 elements, 1 mm, f/6.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 6.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.3339, 0.0421, (1.613, 57.6)),  # 1
    (-0.3131, 0.018, (1.53, 51.9)),
    (1.848, 0.0601, None),
    (-0.3316, 0.018, (1.547, 45.7)),
    (0.3131, 0.03909, None),  # 5
    (0.0, 0.02601, None),  # 6: stop
    (0.0, 0.015, (1.547, 45.7)),
    (0.2672, 0.0301, (1.613, 57.6)),
    (-0.3181, 0.897, None),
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
