"""US5798870A/embodiment-3: microscope objective, 8 elements, 10 mm, NA 0.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 10

ROWS = [  # radius (0 is flat), thickness, index
    (-11.9087, 1.55, 1.5268),  # 1
    (17.0491, 3.5, 1.6034),
    (-22.4254, 24.55, None),
    (-166.52, 1.2, 1.6727),
    (23.5021, 3.8, 1.4339),  # 5
    (-23.5021, 0.2, None),
    (23.5021, 3.8, 1.4339),
    (-23.5021, 1.5, 1.6034),
    (-99.141, 0.2, None),
    (13.817, 4.95, 1.4978),  # 10
    (63.39, 0.4, None),
    (9.25, 10.0, 1.5638),
    (4.9107, 2.1, None),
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
