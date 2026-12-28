"""US5444573A/example-1: microscope objective, 10 elements, 4.5 mm, NA 0.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 7.65

ROWS = [  # radius (0 is flat), thickness, index
    (-7.1523, 1.25, 1.51821),  # 1
    (43.7916, 2.7935, 1.58144),
    (-9.8259, 17.3221, None),
    (105.0178, 1.0, 1.6134),
    (11.0633, 4.69, 1.43389),  # 5
    (-6.3106, 1.2, 1.6134),
    (-36.7613, 0.95, None),
    (12.3591, 4.78, 1.43389),
    (-8.5818, 1.2, 1.49782),
    (-14.6039, 0.3, None),  # 10
    (10.8491, 4.06, 1.43389),
    (-9.6017, 1.1, 1.6134),
    (-62.099, 0.15, None),
    (3.5087, 4.8303, 1.6968),
    (2.008, 0.52173, None),  # 15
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
