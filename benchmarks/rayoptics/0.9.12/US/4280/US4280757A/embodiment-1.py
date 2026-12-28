"""US4280757A/embodiment-1: microscope objective, 8 elements, 1 mm, NA 0.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.3

ROWS = [  # radius (0 is flat), thickness, index
    (11.4926, 0.2051, 1.6425),  # 1
    (1.0258, 0.6177, 1.43389),
    (-1.1828, 0.2076, 1.50847),
    (-2.9945, 2.0385, None),
    (2.148, 0.6177, 1.43389),  # 5
    (-1.4447, 0.173, 1.56883),
    (-3.8496, 0.0259, None),
    (1.4916, 0.4571, 1.497),
    (-5.4807, 0.0124, None),
    (0.8122, 0.6425, 1.43389),  # 10
    (-1.226, 0.3089, 1.61659),
    (0.9781, 0.13041, None),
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
out["fg1"] = float(build(ROWS[4:12]).fl_obj)
out["fg2"] = float(build(ROWS[0:4]).fl_obj)
print(json.dumps(out))
