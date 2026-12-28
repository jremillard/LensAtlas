"""US5532879A/embodiment-3: microscope system, 9 elements, 1.6 mm, NA 0.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.416

ROWS = [  # radius (0 is flat), thickness, index
    (-0.622, 0.05, 1.61266),  # 1
    (0.0, 0.1, 1.66755),
    (-0.982, 0.16, None),
    (-6.97, 0.04, 1.7495),
    (1.742, 0.13, 1.6172),  # 5
    (-1.03, 2.0, None),
    (0.746, 0.05, 1.72),
    (-5.997, 0.004, None),
    (0.243, 0.1, 1.60311),
    (0.0, 0.06, 1.60342),  # 10
    (0.268, 0.03, None),
    (0.84, 0.03, 1.68893),
    (0.157, 0.46, None),
    (0.871, 0.05, 1.56384),
    (-0.46, 0.4, None),  # 15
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
