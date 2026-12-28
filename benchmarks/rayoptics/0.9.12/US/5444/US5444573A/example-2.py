"""US5444573A/example-2: microscope objective, 10 elements, 4.5 mm, NA 0.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 7.65

ROWS = [  # radius (0 is flat), thickness, index
    (-7.079, 1.25, 1.51821),  # 1
    (67.9051, 2.78, 1.59551),
    (-9.7705, 17.0784, None),
    (407.0275, 1.0274, 1.6134),
    (10.8692, 4.69, 1.43389),  # 5
    (-6.2194, 1.3, 1.6134),
    (-30.0783, 0.95, None),
    (11.3227, 4.78, 1.43389),
    (-9.4694, 1.2, 1.59551),
    (-14.2443, 0.3, None),  # 10
    (11.4787, 4.06, 1.43389),
    (-9.3593, 1.23, 1.6968),
    (-33.6687, 0.15, None),
    (3.5069, 4.83, 1.6968),
    (1.9916, 0.52175, None),  # 15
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
