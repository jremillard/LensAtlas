"""US5699196A/embodiment-2: microscope objective, 9 elements, 1 mm, NA 0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.5

ROWS = [  # radius (0 is flat), thickness, index
    (-1.6614, 0.38, 1.48749),  # 1
    (2.3057, 1.0873, 1.56882),
    (-3.1994, 6.8005, None),
    (9.5621, 0.22, 1.58144),
    (2.4155, 1.2601, 1.43425),  # 5
    (-1.5994, 0.18, 1.57501),
    (-7.3518, 0.02, None),
    (2.4624, 0.6554, 1.49782),
    (-9.5013, 0.02, None),
    (1.2674, 1.0324, 1.43425),  # 10
    (-3.6359, 0.18, 1.50137),
    (1.7404, 0.03, None),
    (0.6336, 0.5618, 1.77278),
    (0.4204, 0.218, None),
    (0.0, 0.17, 1.52216),  # 15
    (0.0, -0.08923, None),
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
