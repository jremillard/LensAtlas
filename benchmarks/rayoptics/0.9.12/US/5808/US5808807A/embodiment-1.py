"""US5808807A/embodiment-1: microscope objective, 6 elements, 10 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8

ROWS = [  # radius (0 is flat), thickness, index
    (-13.121, 1.0, 1.6688),  # 1
    (-24.033, 0.2, None),
    (130.492, 3.5, 1.8038),
    (-29.47, 21.91, None),
    (16.702, 2.5, 1.62),  # 5
    (-20.807, 2.5, 1.8046),
    (9.601, 6.0, 1.7186),
    (-35.877, 0.1, None),
    (5.192, 6.0, 1.8041),
    (3.967, 1.12, None),  # 10
    (0.0, 0.17, 1.5222),
    (0.0, 0.09925, None),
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
