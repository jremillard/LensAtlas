"""US4174151A/embodiment-3: microscope objective, 6 elements, 1 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.8

ROWS = [  # radius (0 is flat), thickness, index
    (-0.994, 0.4047, 1.71736),  # 1
    (-1.6858, 0.4585, None),
    (5.9704, 0.3663, 1.4925),
    (-1.2987, 0.2382, 1.6727),
    (-1.8365, 1.259, None),  # 5
    (2.3545, 0.3548, 1.4925),
    (-1.2806, 0.146, 1.78472),
    (-4.4237, 0.0064, None),
    (0.8803, 0.2702, 1.79952),
    (2.418, 0.7586, None),  # 10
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
