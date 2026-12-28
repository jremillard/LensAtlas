"""US12498553B2/example-2: microscope objective, 17 elements, 3.33 mm, NA 1.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 9.4572

ROWS = [  # radius (0 is flat), thickness, index
    (10.482, 6.5, 1.8545),  # 1
    (44.29, 4.84, 1.9165),
    (4.692, 3.11, None),
    (-3.629, 3.15, 1.8548),
    (11.102, 5.77, 1.8503),  # 5
    (-7.95, 0.2, None),
    (-22.698, 0.92, 1.816),
    (18.436, 4.77, 1.4388),
    (-7.928, 0.91, 1.6127),
    (-17.265, 0.2, None),  # 10
    (36.566, 1.3, 1.6638),
    (63.109, 0.2, None),
    (49.451, 5.8, 1.5691),
    (-9.501, 0.9, 1.788),
    (-21.27, 0.2, None),  # 15
    (12.884, 8.64, 1.4339),
    (-15.062, 0.9, 1.6541),
    (39.599, 0.2, None),
    (11.149, 6.84, 1.4388),
    (-17.298, 0.93, 1.6127),  # 20
    (-80.0, 0.2, None),
    (13.1, 2.73, 1.5932),
    (53.55, 0.2, None),
    (3.49, 3.98, 1.9538),
    (1.801, 0.48, 1.5182),  # 25
    (0.0, 0.05, 1.5148),
    (0.0, 0.17, 1.5244),
    (0.0, 0.1, 1.5148),
    (0.0, -0.0031, None),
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
