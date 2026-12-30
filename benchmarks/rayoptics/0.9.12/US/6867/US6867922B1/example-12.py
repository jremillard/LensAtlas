"""Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 39
EPD = 1.0  # no value depends on it
DISTANCE = 100.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -4.160344e-10, -8.173641e-13, -1.847702e-17, 4.021619e-21, -2.340365e-25, 0.0),
    8: (0.0, -2.925267e-08, -4.791237e-12, -1.125265e-15, 2.851327e-19, -7.149298e-23, 5.496942e-27),
    9: (0.0, -2.893504e-08, -2.541889e-13, -6.29407e-16, 3.161482e-19, -7.755999e-23, 6.72438e-27),
    33: (0.0, -1.243269e-09, 9.266574e-15, 1.75009e-18, 1.684224e-22, -4.123949e-27, 7.154662e-31),
    52: (0.0, 7.000926e-08, 1.194152e-11, 6.581947e-17, -3.532015e-19, 9.339549e-23, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (763.804, 16.049, 1.5602),  # 1
    (-469.191, 0.1, None),
    (203.77, 24.476, 1.5602),
    (-641.97, 0.1, None),
    (119.26, 11.0, 1.5602),  # 5
    (92.02, 22.304, None),
    (502.773, 11.0, 1.5602),
    (129.649, 23.277, None),
    (-196.636, 11.0, 1.5602),
    (209.045, 28.905, None),  # 10
    (-167.151, 13.779, 1.5602),
    (-219.66, 0.1, None),
    (-1321.329, 26.454, 1.5602),
    (-146.82, 0.1, None),
    (147.157, 40.974, 1.5602),  # 15
    (-429.701, 7.902, None),
    (-773.858, 12.082, 1.5602),
    (-329.557, 6.785, None),
    (-243.442, 11.0, 1.5602),
    (186.253, 28.938, None),  # 20
    (-194.264, 11.0, 1.5602),
    (196.773, 37.307, None),
    (-134.218, 12.871, 1.5602),
    (-1172.511, 13.767, None),
    (-298.586, 22.347, 1.5602),  # 25
    (-179.413, 0.1, None),
    (-10481.48, 43.039, 1.5602),
    (-223.758, 0.1, None),
    (3482.244, 42.189, 1.5602),
    (-296.976, 0.1, None),  # 30
    (204.855, 60.135, 1.5602),
    (-2315.303, 0.1, None),
    (182.054, 27.702, 1.5602),
    (359.872, 10.166, None),
    (828.315, 11.005, 1.5602),  # 35
    (146.178, 44.572, None),
    (-317.652, 11.0, 1.5602),
    (142.088, 40.682, None),
    (-196.848, 11.0, 1.5602),
    (610.693, 8.809, None),  # 40
    (2057.736, 24.233, 1.5602),
    (-278.801, 0.1, None),
    (606.192, 33.247, 1.5602),
    (-282.084, 50.656, None),
    (333.953, 30.963, 1.5602),  # 45
    (-1154.203, 7.373, None),
    (192.072, 30.277, 1.5602),
    (709.117, 2.142, None),
    (140.357, 25.979, 1.5602),
    (271.887, 49.191, None),  # 50
    (246.87, 36.087, 1.5602),
    (843.329, 35.436, None),  # 52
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
