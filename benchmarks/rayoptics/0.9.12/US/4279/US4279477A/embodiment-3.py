"""US4279477A/embodiment-3: microscope objective, 6 elements, 1 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.8

ROWS = [  # radius (0 is flat), thickness, index
    (-25.0452, 0.1818, 1.48749),  # 1
    (-0.7026, 0.1042, 1.61659),
    (-2.525, 0.0303, None),
    (1.156, 0.1696, 1.48749),
    (49.8194, 1.5147, None),  # 5
    (0.3793, 0.1818, 1.43389),
    (-0.5343, 0.0418, 1.57957),
    (-5.2569, 0.0048, None),
    (0.3313, 0.2333, 1.61659),
    (0.2168, -0.00245, None),  # 10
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
