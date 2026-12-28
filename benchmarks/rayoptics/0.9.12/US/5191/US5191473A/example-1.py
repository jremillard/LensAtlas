"""US5191473A/example-1: microscope objective, 9 elements, 16.75 mm, NA 0.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 15.075

ROWS = [  # radius (0 is flat), thickness, index
    (30.28, 3.63, 1.639),  # 1
    (-54.235, 0.15, None),
    (9.606, 4.95, 1.439),
    (-40.37, 3.0, 1.676),
    (6.281, 4.5, None),  # 5
    (-7.201, 2.84, 1.498),
    (11.334, 5.99, 1.439),
    (-11.227, 2.52, None),
    (23.794, 4.78, 1.439),
    (-17.018, 0.78, None),  # 10
    (13.747, 3.88, 1.439),
    (-912.162, 0.17, None),
    (7.93, 5.14, 1.439),
    (-22.517, 1.76, 1.652),
    (7.35, 3.0, None),  # 15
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
