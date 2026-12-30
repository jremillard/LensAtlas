"""Lithography lens for 248 nm, NA 0.6, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 27
EPD = 1.0  # no value depends on it
DISTANCE = 100.0  # of the object

ASPHERES = {  # surface: K, A6, A8, A10
    14: (-0.155228, -2.04903e-13, -7.41494e-18, -4.48612e-22),
    23: (1.226042, 2.96594e-12, 7.59924e-16, 1.83884e-20),
    28: (-4.147803, 3.6683e-14, 6.7217e-18, -1.47266e-22),
    32: (1.242956, -4.14278e-13, -1.9405e-17, -1.16377e-21),
    37: (6.463783, -4.00826e-11, -1.62903e-14, -7.6143e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2265.27179, 21.640451, 1.508379),  # 1
    (-339.80466, 0.5, None),
    (482.60945, 19.815943, 1.508379),
    (-513.43237, 0.5, None),
    (297.28511, 22.277346, 1.508379),  # 5
    (-500.64842, 0.50723, None),
    (244.67756, 39.706568, 1.508379),
    (90.13996, 20.734206, None),
    (-198.94142, 12.5, 1.508379),
    (116.94032, 22.785188, None),  # 10
    (-104.1536, 12.5, 1.508379),
    (558.88708, 43.481726, None),
    (-1360.69681, 35.127935, 1.508379),
    (-144.23023, 0.592023, None),
    (1469.14372, 34.145254, 1.508379),  # 15
    (-224.07257, 0.5, None),
    (236.25249, 38.140534, 1.508379),
    (-528.60765, 0.5, None),
    (129.22733, 41.310932, 1.508379),
    (113.82504, 20.736917, None),  # 20
    (0.0, 12.5, 1.508379),
    (138.86663, 25.753978, None),
    (-149.32527, 12.5, 1.508379),
    (196.66021, 26.226328, None),
    (-122.32449, 45.0, 1.508379),  # 25
    (-120.23892, 25.666094, None),
    (0.0, 15.00171, None),
    (264.48744, 40.776135, 1.508379),
    (-287.14987, 37.805393, None),
    (226.79195, 30.868306, 1.508379),  # 30
    (0.0, 0.505442, None),
    (191.67845, 31.132091, 1.508379),
    (1624.73913, 9.938007, None),
    (-501.74689, 12.5, 1.508379),
    (0.0, 58.345592, None),  # 35
    (68.20216, 45.0, 1.508379),
    (136.88589, 30.4, None),  # 37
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
                coefs=[0.0, 0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
