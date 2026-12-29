"""US7646533B2/table-5: catadioptric microscope objective, 11 elements, 3.5828 mm, NA 0.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 266.0  # nm
STOP = 1
EPD = 6.9506

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 30.49, None),  # 1: stop
    (106.552, 3.5, 1.499683),
    (-18.789, 57.934, None),
    (65.271, 4.0, 1.499683),
    (-16.919, 10.02, None),  # 5
    (15.6, 3.2, 1.499683),
    (5.663, 2.0, None),
    (18.878, 4.0, 1.499683),
    (-47.873, 16.949, None),
    (43.167, 5.0, 1.499683),  # 10
    (-7.278, 1.555, None),
    (7.208, 11.03, 1.499683),
    (-7.494, 1.144, None),
    (0.0, 11.0, None),
    (-45.955, 9.963, 1.499683),  # 15
    (-40.125, 9.573, None),
    (-150.981, -9.573, "mirror"),
    (-40.125, -9.963, 1.499683),
    (-45.955, -11.0, None),
    (47.474, 11.0, "mirror"),  # 20
    (-45.955, 9.963, 1.499683),
    (-40.125, 9.573, None),
    (0.0, 3.735, None),
    (0.0, 16.129, None),
    (-267.813, 3.968, 1.499683),  # 25
    (-687.224, -3.968, "mirror"),
    (-267.813, -16.129, None),
    (24.383, 16.129, "mirror"),
    (-267.813, 3.968, 1.499683),
    (-687.224, 0.3, None),  # 30
]


def build(table, epd, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(table, start=1):
        if index == "mirror":
            sm.add_surface([radius, thickness, "REFL"])
        else:
            sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {}
out["bf"] = abs(float(lens.bfl))
print(json.dumps(out))
