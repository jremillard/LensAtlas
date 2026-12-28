"""US5739958A/embodiment-4: microscope objective, 13 elements, 3 mm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.2

ROWS = [  # radius (0 is flat), thickness, index
    (64.1774, 2.0, 1.80518),  # 1
    (-5.0231, 1.0, 1.6765),
    (9.535, 5.2221, None),
    (-3.0054, 3.1462, 1.50847),
    (7.7479, 6.4566, 1.497),  # 5
    (-7.0957, 0.2, None),
    (25.0641, 1.0, 1.7865),
    (9.2156, 4.8, 1.43875),
    (-10.7969, 1.1, 1.6134),
    (-19.0855, 1.9182, None),  # 10
    (17.0558, 3.3, 1.497),
    (-33.8588, 1.0, 1.6134),
    (19.7362, 2.7, 1.43875),
    (-95.3605, 2.3509, None),
    (8.912, 4.5, 1.43875),  # 15
    (-15.3942, 1.0, 1.6445),
    (-51.104, 0.2, None),
    (5.5705, 2.0003, 1.7865),
    (11.7635, 3.28, None),
    (0.0, 1.2, 1.59108),  # 20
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
