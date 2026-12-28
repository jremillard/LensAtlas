"""US4505553A/embodiment-1: microscope objective, 11 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.125029

ROWS = [  # radius (0 is flat), thickness, index
    (-2.3284, 0.4886, 1.762),  # 1
    (2.0551, 1.1751, 1.84666),
    (-23.0151, 1.5622, None),
    (41.117, 0.47, 1.651),
    (2.7662, 2.7035, 1.43389),  # 5
    (-2.6595, 0.5288, 1.6134),
    (-5.083, 0.0588, None),
    (10.0795, 1.4515, 1.43389),
    (-9.7082, 0.0588, None),
    (4.5466, 2.3913, 1.43389),  # 10
    (-4.8696, 0.899, 1.6445),
    (2.9005, 2.153, 1.617),
    (-7.6294, 0.0588, None),
    (2.6031, 1.1463, 1.497),
    (4.3047, 0.0495, None),  # 15
    (1.0788, 1.2472, 1.618),
    (0.8312, 0.338, None),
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
