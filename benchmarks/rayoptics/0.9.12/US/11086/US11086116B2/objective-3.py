"""US11086116B2/objective-3: microscope objective, 15 elements, 4.5 mm, NA 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 12.6

ROWS = [  # radius (0 is flat), thickness, index
    (9.5466, 2.0, 1.8629),  # 1
    (14.6738, 1.5268, None),
    (9.122, 3.1904, 1.53947),
    (42.8204, 1.0802, 1.82017),
    (4.8061, 4.5371, None),  # 5
    (-4.783, 2.1485, 1.61669),
    (135.9473, 4.5347, 1.59732),
    (-7.8039, 0.2365, None),
    (387.156, 6.0862, 1.43986),
    (-7.7734, 0.55, 1.64132),  # 10
    (48.8922, 3.1086, 1.57098),
    (-19.2828, 0.2, None),
    (19.3251, 6.185, 1.57098),
    (-15.4508, 0.55, 1.64132),
    (14.1539, 6.4782, 1.43986),  # 15
    (-16.6134, 0.125, None),
    (9.268, 3.0976, 1.57098),
    (16.567, 0.125, None),
    (5.1937, 3.3311, 1.82017),
    (6.1045, 0.2119, None),  # 20
    (4.2803, 2.7768, 2.15859),
    (1.4658, 0.45, 1.52458),
    (0.0, 0.1829, 1.51793),
    (0.0, 0.17, 1.52626),
    (0.0, 0.0, None),  # 25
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
