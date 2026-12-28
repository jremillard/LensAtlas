"""US6560032B2/embodiment-6: microscope objective, 6 elements, 15.75 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 12.6

ROWS = [  # radius (0 is flat), thickness, index
    (74.9246, 2.8903, 1.43389),  # 1
    (-13.6624, 1.7142, 1.61659),
    (-35.862, 0.4782, None),
    (15.9497, 2.8006, 1.48749),
    (60.0985, 19.9995, None),  # 5
    (7.0917, 3.0035, 1.43389),
    (-9.4752, 0.6899, 1.57957),
    (-67.4687, 0.0821, None),
    (5.8244, 3.8022, 1.61659),
    (3.568, 0.503, None),  # 10
    (0.0, 1.0016, 1.50378),
    (0.0, 0.261, 1.51548),
    (0.0, 0.17, 1.523),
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
