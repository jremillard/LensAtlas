"""US11067782B2/embodiment-2: microscope objective, 9 elements, 18 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius (0 is flat), thickness, index
    (13.4114, 3.5506, 1.43875),  # 1
    (80.1116, 0.2477, None),
    (9.51, 4.1976, 1.43875),
    (-4894.9503, 2.9253, 1.51633),
    (4.999, 5.3154, None),  # 5
    (-7.3204, 5.8075, 1.51633),
    (9.6194, 4.8192, 1.43875),
    (-15.5835, 0.5799, None),
    (18.2055, 4.5858, 1.43875),
    (-15.1824, 0.0001, None),  # 10
    (18.0798, 2.8156, 1.43875),
    (-133.1377, 0.0007, None),
    (12.3222, 3.4892, 1.497),
    (-13.1778, 5.8075, 1.61336),
    (10.8352, 3.6857, None),  # 15
    (0.0, 0.17, 1.52397),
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
