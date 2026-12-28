"""US11402618B2/embodiment-3: microscope objective, 8 elements, 45 mm, NA 0.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius (0 is flat), thickness, index
    (14.5782, 2.561, 1.49846),  # 1
    (-298.0967, 2.7071, None),
    (14.2892, 2.7047, 1.43986),
    (-18.625, 1.0, 1.48769),
    (26.1604, 0.2, None),  # 5
    (8.7004, 2.5754, 1.43986),
    (-525.6645, 2.4838, 1.77621),
    (5.9627, 3.2849, None),
    (-12.166, 1.261, 1.69979),
    (7.9967, 13.47, 1.49846),  # 10
    (-19.2275, 1.0, None),
    (14.9766, 2.4515, 1.51825),
    (-49.7449, 13.3561, None),
    (0.0, 0.17, 1.52626),
    (0.0, 0.0031, None),  # 15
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
