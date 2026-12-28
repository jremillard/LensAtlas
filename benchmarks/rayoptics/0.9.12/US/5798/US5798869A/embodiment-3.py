"""US5798869A/embodiment-3: microscope objective, 13 elements, 5 mm, NA 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 10

ROWS = [  # radius (0 is flat), thickness, index
    (-11.386, 5.0, 1.56384),  # 1
    (17.707, 6.0, 1.68893),
    (-26.604, 12.4, None),
    (-563.685, 1.8, 1.60342),
    (17.653, 6.7, 1.43385),  # 5
    (-13.649, 1.3, 1.60342),
    (-40.212, 0.1, None),
    (28.734, 5.0, 1.43385),
    (-25.052, 1.0, 1.552),
    (44.231, 3.8, 1.49782),  # 10
    (-38.463, 0.1, None),
    (16.874, 5.7, 1.43385),
    (-19.412, 1.5, 1.60342),
    (-108.446, 0.15, None),
    (8.641, 4.0, 1.49782),  # 15
    (24.557, 0.2, None),
    (5.584, 6.0, 1.77073),
    (1.031, 0.65, 1.51823),
    (0.0, 0.1713, 1.51536),
    (0.0, 0.17, 1.523),  # 20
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
