"""US6717739B2/embodiment-3: stereo microscope objective, 8 elements, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 60.0  # printed for the strongest magnification

ROWS = [  # radius (0 is flat), thickness, index
    (255.98, 17.56, 1.52855),  # 1
    (-794.95, 17.86, None),
    (-105.15, 10.67, 1.63775),
    (201.59, 27.12, 1.80518),
    (-457.69, 0.53, None),  # 5
    (487.71, 10.67, 1.63775),
    (126.76, 55.97, 1.52855),
    (-158.41, 0.27, None),
    (183.88, 10.67, 1.80518),
    (83.11, 45.32, 1.52855),  # 10
    (-977.72, 0.27, None),
    (66.82, 51.14, 1.52855),
    (192.62, 42.02414, None),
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
