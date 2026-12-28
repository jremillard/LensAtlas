"""US4234242A/example-3: camera lens, 6 elements, 100 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 1.8

ROWS = [  # radius (0 is flat), thickness, index
    (97.968, 6.79, 1.76682),  # 1
    (3352.693, 0.19, None),
    (38.776, 8.05, 1.79713),
    (66.579, 2.52, None),
    (134.941, 1.94, 1.71714),  # 5
    (31.254, 11.58, None),
    (0.0, 10.619, None),  # 7: stop
    (-32.533, 1.94, 1.64841),
    (-423.785, 9.6, 1.76682),
    (-40.463, 0.19, None),  # 10
    (760.402, 5.53, 1.71313),
    (-104.405, 74.2, None),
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
        sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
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
