"""Catadioptric lithography lens for 193 nm, 4 times smaller, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it
DISTANCE = 3.2  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (90.5124, 15.0029, 1.5607691),  # 1
    (142.8582, 1.5025, None),
    (182.2398, 25.9982, 1.5607691),
    (-299.07, 9.74, None),
    (-86.3963, 20.8177, 1.5607691),  # 5
    (-85.4725, 21.4984, None),
    (-241.1435, 9.5051, 1.5607691),
    (-279.9286, 11.347, None),
    (-65.7503, 9.515, 1.5607691),
    (-122.0252, 14.9563, None),  # 10
    (-467.2583, 15.0053, 1.5607691),
    (-421.69, 3.0012, None),
    (92.35, 15.0042, 1.5607691),
    (64.0283, 15.0038, None),
    (0.0, 35.0, 1.5607691),  # 15
    (0.0, 35.0, 1.5607691),
    (0.0, 5.0056, None),
    (-199.4415, 10.0012, 1.5607691),
    (-161.8844, -10.0012, "mirror"),
    (-199.4415, -5.0056, None),  # 20
    (0.0, -35.0, 1.5607691),
    (0.0, -35.0, 1.5607691),
    (0.0, -0.9026, None),
    (-57.6041, -9.5017, 1.5607691),
    (-920.0489, -0.4015, None),  # 25
    (-98.133, -11.2929, 1.5607691),
    (-316.5883, -2.0022, None),
    (-92.5216, -5.9018, 1.5607691),
    (502.4227, -0.5, None),
    (274.9772, -21.9375, 1.5607691),  # 30
    (-768.7248, -0.1933, None),  # 31
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
