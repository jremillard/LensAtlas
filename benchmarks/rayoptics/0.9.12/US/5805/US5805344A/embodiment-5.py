"""Lithography lens for 248 nm, NA 0.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 30  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 138.409  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    42: (-0.33753, 6.179381e-08, -3.925351e-10, 1.585343e-12, -1.843319e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (930.3, 23.651, 1.5084),  # 1
    (-278.6119, 0.903, None),
    (223.9529, 64.885, 1.5084),
    (-615.0526, 0.837, None),
    (338.2442, 5.968, 1.5084),  # 5
    (119.1255, 18.26, None),
    (-457.7663, 6.722, 1.5084),
    (521.2617, 15.918, None),
    (-470.3372, 11.159, 1.5084),
    (329.2273, 32.346, None),  # 10
    (-79.8352, 11.143, 1.5084),
    (545.0078, 7.974, None),
    (7884.3462, 44.592, 1.5084),
    (-155.3686, 0.86, None),
    (560.123, 43.244, 1.5084),  # 15
    (-235.1212, 0.854, None),
    (493.3688, 29.453, 1.5084),
    (-576.3608, 0.854, None),
    (413.6605, 22.508, 1.5084),
    (-1827.7591, 0.854, None),  # 20
    (210.0563, 23.049, 1.5084),
    (787.2641, 71.559, None),
    (-855.8139, 8.109, 1.5084),
    (98.8737, 27.165, None),
    (-153.2442, 10.669, 1.5084),  # 25
    (417.3767, 52.341, None),
    (-72.4729, 10.968, 1.5084),
    (2643.0756, 11.192, None),
    (-322.1126, 22.704, 1.5084),
    (-137.8365, 1.279, None),  # 30
    (-5876.7456, 34.318, 1.5084),
    (-147.0938, 0.854, None),
    (628.2663, 32.223, 1.5084),
    (-345.6471, 0.854, None),
    (243.4254, 26.062, 1.5084),  # 35
    (1821.2525, 0.854, None),
    (156.8171, 36.395, 1.5084),
    (338.0123, 0.855, None),
    (104.702, 64.828, 1.5084),
    (72.3277, 51.845, None),  # 40
    (45.4012, 20.617, 1.5084),
    (98.9903, 9.87, None),  # 42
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
