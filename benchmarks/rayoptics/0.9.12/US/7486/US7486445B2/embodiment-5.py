"""US7486445B2/embodiment-5: microscope objective, 14 elements, 3 mm, NA 1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 7.8

ROWS = [  # radius (0 is flat), thickness, index
    (7.2498, 2.4061, 1.738),  # 1
    (35.9211, 1.8956, None),
    (-40.4882, 0.8, 1.5163),
    (3.7952, 2.5, None),
    (-6.4981, 4.4761, 1.63797),  # 5
    (11.0412, 4.6101, 1.60298),
    (-7.1623, 0.829, None),
    (-8.8271, 1.0, 1.63797),
    (9.9845, 4.5169, 1.43873),
    (-13.6626, 0.2, None),  # 10
    (19.5522, 4.851, 1.43873),
    (-9.1275, 1.0, 1.63797),
    (-33.2939, 0.882, None),
    (11.6369, 3.7073, 1.43873),
    (-132.5259, 1.0, 1.63797),  # 15
    (7.9276, 5.9486, 1.49692),
    (-26.7434, 0.2, None),
    (8.8442, 3.2272, 1.60298),
    (62.3111, 0.12, None),
    (3.6502, 4.2001, 1.88298),  # 20
    (1.6496, 0.5, 1.45852),
    (0.0, 0.32, 1.4043),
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
