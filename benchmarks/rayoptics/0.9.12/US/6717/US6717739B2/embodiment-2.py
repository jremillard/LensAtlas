"""US6717739B2/embodiment-2: stereo microscope objective, 8 elements, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 44.0  # printed for the strongest magnification

ROWS = [  # radius (0 is flat), thickness, index
    (138.32, 14.17, 1.497),  # 1
    (-1150.29, 9.6, None),
    (-106.88, 7.83, 1.61336),
    (135.47, 17.53, 1.80518),
    (-480.42, 10.98, None),  # 5
    (-544.7, 7.83, 1.61336),
    (129.7, 29.22, 1.497),
    (-120.0, 0.2, None),
    (145.9, 7.83, 1.80518),
    (67.35, 27.68, 1.497),  # 10
    (-1012.75, 20.41, None),
    (57.59, 37.6, 1.497),
    (217.52, 42.02375, None),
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
