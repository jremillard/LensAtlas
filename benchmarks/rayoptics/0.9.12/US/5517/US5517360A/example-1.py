"""US5517360A/example-1: microscope objective, 14 elements, 3 mm, NA 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8.4

ROWS = [  # radius (0 is flat), thickness, index
    (8.4836, 6.7011, 1.80518),  # 1
    (-270.3729, 2.0409, 1.74),
    (3.4631, 3.2, None),
    (-3.0648, 1.0, 1.6765),
    (8.8483, 5.734, 1.618),  # 5
    (-7.866, 0.15, None),
    (-145.8837, 3.1, 1.456),
    (-8.7662, 0.3, None),
    (37.6734, 1.0, 1.74),
    (16.9602, 6.5, 1.43875),  # 10
    (-6.4981, 1.0, 1.6765),
    (-25.511, 0.15, None),
    (17.4921, 4.5, 1.43875),
    (-18.9938, 1.0, 1.6134),
    (10.4406, 5.3, 1.497),  # 15
    (-11.0685, 0.3, None),
    (8.7588, 2.1418, 1.56907),
    (20.4857, 0.1, None),
    (3.2177, 3.84, 1.883),
    (1.8192, 0.6, 1.51633),  # 20
    (0.0, 0.14, 1.51548),
    (0.0, 0.17, 1.521),
]


def build(rows, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == min(STOP, len(rows)):
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS)
out = {}
out["f"] = float(lens.fl_obj)  # 1 / power, also if the last medium is not air
out["bf"] = float(lens.bfl)
print(json.dumps(out))
