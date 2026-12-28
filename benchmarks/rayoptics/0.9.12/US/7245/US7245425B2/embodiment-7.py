"""US7245425B2/embodiment-7: microscope objective, 10 elements, 10 mm, NA 0.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 13

ROWS = [  # radius (0 is flat), thickness, index
    (-12.863, 1.7, 1.5688),  # 1
    (15.359, 5.3, 1.6889),
    (-34.91, 10.9, None),
    (-117.68, 1.8, 1.6126),
    (18.458, 9.0, 1.4978),  # 5
    (-13.612, 2.0, 1.8052),
    (-22.761, 0.1, None),
    (20.543, 8.5, 1.43385),
    (-20.543, 1.8, 1.6126),
    (44.998, 4.0, 1.569),  # 10
    (-41.984, 0.2, None),
    (17.85, 4.3, 1.569),
    (46.767, 0.1, None),
    (9.816, 7.4, 1.804),
    (7.603, 5.0, None),  # 15
    (0.0, 0.17, 1.523),
    (0.0, 0.0, None),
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
