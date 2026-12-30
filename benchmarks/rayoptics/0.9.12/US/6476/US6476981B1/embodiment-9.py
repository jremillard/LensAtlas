"""Projection television lens with plastic aspheres, 13.1 mm F/3, embodiment 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.66  # no value depends on it
DISTANCE = 637.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-92.22774, 1.971099e-05, -2.475828e-08, 2.896435e-11, -1.109442e-14, 3.375709e-19, 1.911005e-21),
    2: (-7.69473, 1.683886e-05, -2.895817e-08, 4.193713e-11, -2.624312e-14, 7.529653e-19, 1.776388e-21),
    17: (-29.60278, 2.255141e-05, -8.83763e-08, -1.650042e-10, 4.092086e-13, -1.785349e-17, 7.020797e-20),
    18: (-63.02929, 2.609136e-05, -6.655522e-08, -1.64352e-10, 4.358646e-13, -1.166587e-17, -1.896072e-23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4494.27, 4.650422, 1.489992),  # 1
    (1456.582, 0.245643, None),
    (71.2524, 1.297247, 1.6968),
    (22.21056, 10.53273, None),
    (106.661, 2.845912, 1.61293),  # 5
    (64.49724, 1.563557, None),
    (52.84431, 2.664931, 1.63854),
    (25.63078, 36.21167, None),
    (45.55582, 10.079, 1.69895),
    (-98.05225, 2.977628, None),  # 10
    (0.0, 20.33078, None),
    (-28.83125, 4.114032, 1.78472),
    (25.46096, 8.342249, 1.6968),
    (-61.86268, 1.199754, None),
    (37.6032, 9.396622, 1.63854),  # 15
    (-47.60497, 0.2506909, None),
    (66.75076, 1.753369, 1.489992),
    (363.9572, 5.0, None),
    (0.0, 32.5, 1.5168),
    (0.0, 3.0, None),  # 20
    (0.0, 2.75, 1.471693),
    (0.0, 1.760414, None),  # 22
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
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
