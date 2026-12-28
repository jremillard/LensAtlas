"""US11067782B2/embodiment-5: microscope objective, 9 elements, 18 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius (0 is flat), thickness, index
    (13.3555, 3.5499, 1.43875),  # 1
    (150.4251, 0.2455, None),
    (10.3743, 4.1912, 1.43875),
    (-57.3403, 2.9219, 1.51633),
    (5.2899, 5.6266, None),  # 5
    (-7.0784, 4.4936, 1.51633),
    (9.3243, 4.8153, 1.43875),
    (-12.6425, 1.6907, None),
    (17.9913, 4.4714, 1.43875),
    (-15.4487, 0.1753, None),  # 10
    (13.1885, 2.8056, 1.43875),
    (-140.679, 0.1967, None),
    (12.5828, 3.4815, 1.43875),
    (-12.8014, 4.1434, 1.61336),
    (10.0734, 3.7134, None),  # 15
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
