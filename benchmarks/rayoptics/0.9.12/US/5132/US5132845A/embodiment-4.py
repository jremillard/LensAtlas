"""US5132845A/embodiment-4: microscope objective, 19 elements, 0.72 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.296

ROWS = [  # radius (0 is flat), thickness, index
    (-5.0651, 1.0, 1.74),  # 1
    (2.3533, 2.2, 1.56907),
    (-2.7556, 0.1479, None),
    (56.0085, 0.8, 1.883),
    (2.5497, 1.9, None),  # 5
    (9.1457, 1.8, 1.80518),
    (-4.0858, 0.7, 1.6779),
    (3.2786, 2.1, 1.80518),
    (100.7177, 1.4773, None),
    (15.8567, 1.0621, 1.6134),  # 10
    (5.2419, 1.3977, None),
    (-9.1286, 0.9, 1.6134),
    (4.7566, 4.9, 1.43875),
    (-3.3142, 1.0, 1.74),
    (-6.0131, 0.1893, None),  # 15
    (100.4672, 3.6, 1.56907),
    (-5.6572, 1.0, 1.6134),
    (63.6114, 3.1, 1.56907),
    (-11.6822, 0.1, None),
    (14.0673, 2.4, 1.56907),  # 20
    (73.9886, 1.0, 1.6134),
    (6.1745, 4.7, 1.43875),
    (-25.8366, 0.2, None),
    (7.2177, 4.5, 1.618),
    (-6.859, 0.7, 1.6134),  # 25
    (155.906, 0.1, None),
    (2.346, 1.77, 1.6779),
    (3.2257, 1.2558, None),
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
out["bf"] = float(lens.bfl)
print(json.dumps(out))
