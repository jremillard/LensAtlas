"""US7486445B2/embodiment-2: microscope objective, 14 elements, 3 mm, NA 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8.4

ROWS = [  # radius (0 is flat), thickness, index
    (8.8041, 2.9073, 1.8),  # 1
    (18.8036, 4.2261, None),
    (0.0, 0.8, 1.48745),
    (3.5269, 2.4, None),
    (-4.0409, 1.7678, 1.63797),  # 5
    (9.0871, 4.6876, 1.60298),
    (-6.7126, 0.1996, None),
    (-30.3754, 1.0, 1.63797),
    (13.4308, 3.4902, 1.43873),
    (-13.0273, 0.2, None),  # 10
    (29.3071, 3.9412, 1.43873),
    (-9.2538, 1.0, 1.63797),
    (-58.7464, 0.2004, None),
    (13.7643, 4.1918, 1.43873),
    (-18.1665, 1.0, 1.61336),  # 15
    (8.5793, 6.8055, 1.49692),
    (-16.9794, 0.1983, None),
    (8.4959, 4.716, 1.49692),
    (-77.8515, 0.12, None),
    (3.2544, 3.8164, 1.88298),  # 20
    (1.3252, 0.53, 1.5163),
    (0.0, 0.16, 1.51483),
    (0.0, 0.17, 1.52426),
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
