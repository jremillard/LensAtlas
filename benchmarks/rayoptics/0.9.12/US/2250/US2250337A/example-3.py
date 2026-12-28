"""US2250337A/example-3: camera lens, 6 elements, 1 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 1.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.8369, 0.0862, (1.613, 59.4)),  # 1
    (7.008, 0.0021, None),
    (0.4204, 0.1524, (1.613, 59.4)),
    (1.752, 0.0368, (1.621, 36.1)),
    (0.292, 0.1124, None),  # 5
    (0.0, 0.0978, None),  # 6: stop
    (-0.3581, 0.0368, (1.6457, 33.9)),
    (0.7508, 0.1682, (1.644, 48.3)),
    (-0.5053, 0.0021, None),
    (3.003, 0.1209, (1.85, 42)),  # 10
    (-1.067, 0.6501, None),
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
