"""Miniature camera lens, 4 elements, 3.47 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.889986, 0.06682, -0.150813, 0.747063, -2.50799, 4.35472, -4.58714, 0.777784, 0.0, 0.0),
    3: (27.1721, -0.0691207, -0.429749, 0.978449, -2.67882, 3.56133, -3.05677, 0.871618, 0.0, 0.0),
    4: (5.95219, 0.122407, -0.429586, 1.67205, -3.87223, 4.20243, -1.29177, -0.020898, 0.0, 0.0),
    5: (-44.716, 0.266263, -0.434722, 2.39647, -5.45076, 6.91108, -3.92069, 0.709841, 0.0, 0.0),
    6: (-28.2286, -0.111776, 0.308786, -0.549517, 0.53732, -0.314641, 0.108563, -0.0208125, 0.0, 0.0),
    7: (-0.306436, -0.205304, 0.716269, -1.11958, 0.976389, -0.463666, 0.112038, -0.0111329, 0.0, 0.0),
    8: (68.1834, -0.837385, 1.79201, -2.74043, 2.67252, -1.63064, 0.625245, -0.146692, 0.0191926, -0.0010754),
    9: (-23.6679, 0.0051402, -0.15236, 0.173464, -0.110429, 0.0441837, -0.0112574, 0.00176369, -0.000154165, 5.68615e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.15, None),  # 1
    (1.27883, 0.48, 1.53),
    (16.4019, 0.142, None),
    (-3.0757, 0.186, 1.633),
    (-13.4309, 0.868, None),  # 5
    (-21.78, 0.62, 1.633),
    (-1.80939, 0.351, None),
    (-17.4693, 0.35, 1.583),
    (1.35356, 0.3, None),
    (0.0, 0.3, 1.516),  # 10
    (0.0, 0.351, None),  # 11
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
