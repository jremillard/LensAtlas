"""US5739957A/embodiment-2: microscope objective, 11 elements, 4.5 mm, NA 1.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 12.15

ROWS = [  # radius (0 is flat), thickness, index
    (-13.056, 1.56, 1.50378),  # 1
    (14.515, 4.82, 1.58144),
    (-18.693, 11.2, None),
    (17.072, 1.6, 1.6779),
    (7.781, 6.06, 1.43389),  # 5
    (-15.816, 1.49, 1.59551),
    (111.954, 0.84, None),
    (9.398, 6.7, 1.497),
    (-9.387, 1.09, 1.58144),
    (7.835, 4.1, 1.43875),  # 10
    (-118.406, 0.27, None),
    (5.323, 3.01, 1.497),
    (32.904, 0.1, None),
    (2.379, 2.78, 1.7865),
    (1.437, 0.3, 1.50378),  # 15
    (0.0, 0.13, 1.515),
    (0.0, 0.17, 1.523),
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
print(json.dumps(out))
