"""US3749478A/example-2: camera lens, 5 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.4011, 0.0472, (1.58913, 61.11)),  # 1
    (2.3231, 0.0042, None),
    (0.3213, 0.0336, (1.56873, 63.16)),
    (0.5016, 0.0025, None),
    (0.3406, 0.0639, (1.70154, 41.1)),  # 5
    (0.4159, 0.0261, None),
    (0.845, 0.0389, (1.7847, 26.22)),
    (0.196, 0.1127, None),
    (0.0, 0.1451, None),  # 9: stop
    (0.6486, 0.0255, (1.7847, 26.22)),  # 10
    (1.7995, 0.4287, None),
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
