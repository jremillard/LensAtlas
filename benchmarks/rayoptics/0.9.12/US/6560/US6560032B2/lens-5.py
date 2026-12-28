"""US6560032B2/lens-5: microscope objective, 13 elements, 2.79 mm, NA 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 7.812

ROWS = [  # radius (0 is flat), thickness, index
    (6.0653, 3.525, 1.7495),  # 1
    (-10.7669, 2.0011, 1.81554),
    (3.5474, 2.2048, None),
    (-3.1896, 4.0078, 1.52682),
    (14.1265, 4.3074, 1.497),  # 5
    (-6.4196, 0.1024, None),
    (12270.0, 1.1831, 1.52682),
    (7.4278, 7.0111, 1.43389),
    (-7.3882, 1.4027, 1.6134),
    (-15.5102, 0.12, None),  # 10
    (10.625, 6.708, 1.43389),
    (-10.5617, 1.5113, 1.65412),
    (7.9253, 6.0081, 1.6583),
    (-23.8819, 0.0983, None),
    (6.192, 3.0042, 1.617),  # 15
    (11.3443, 0.081, None),
    (3.4197, 3.7352, 1.883),
    (1.7503, 0.5907, 1.51633),
    (0.0, 0.141, 1.51548),
    (0.0, 0.17, 1.523),  # 20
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
