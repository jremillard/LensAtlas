"""Endoscope objective, 45 elements, 3.01 mm, f/4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 65
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 0.02651, -0.006208, 0.0005354),
    5: (-0.2024, 0.01106, 0.029227, -0.15035),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.51, 1.769),  # 1
    (0.0, 0.26, None),
    (0.0, 1.53, 1.8061),
    (0.959, 0.68, None),
    (0.0, 13.61, 1.883),  # 5
    (-7.776, 1.72, None),
    (24.508, 2.46, 1.72047),
    (5.074, 3.41, 1.618),
    (-10.255, 6.63, None),
    (-3.739, 0.75, 1.71736),  # 10
    (5.426, 2.1, 1.883),
    (-11.13, 0.75, None),
    (16.717, 3.42, 1.7725),
    (183.612, 6.76, None),
    (0.0, 4.73, None),  # 15
    (18.498, 27.97, 1.7725),
    (0.0, 0.76, None),
    (24.0, 5.66, 1.497),
    (-7.545, 2.58, 1.7725),
    (-14.35, 2.46, None),  # 20
    (14.35, 2.58, 1.7725),
    (7.545, 5.66, 1.497),
    (-24.0, 0.76, None),
    (0.0, 27.97, 1.7725),
    (-18.498, 4.73, None),  # 25
    (0.0, 4.73, None),
    (18.498, 27.97, 1.7725),
    (0.0, 0.76, None),
    (24.0, 5.66, 1.497),
    (-7.545, 2.58, 1.7725),  # 30
    (-14.35, 2.46, None),
    (14.35, 2.58, 1.7725),
    (7.545, 5.66, 1.497),
    (-24.0, 0.76, None),
    (0.0, 27.97, 1.7725),  # 35
    (-18.498, 4.73, None),
    (0.0, 4.73, None),
    (18.498, 27.97, 1.7725),
    (0.0, 0.76, None),
    (24.0, 5.66, 1.497),  # 40
    (-7.545, 2.58, 1.7725),
    (-14.35, 2.46, None),
    (14.35, 2.58, 1.7725),
    (7.545, 5.66, 1.497),
    (-24.0, 0.76, None),  # 45
    (0.0, 27.97, 1.7725),
    (-18.498, 4.73, None),
    (0.0, 4.73, None),
    (18.498, 27.97, 1.7725),
    (0.0, 0.76, None),  # 50
    (24.0, 5.66, 1.497),
    (-7.545, 2.58, 1.7725),
    (-14.35, 2.46, None),
    (14.35, 2.58, 1.7725),
    (7.545, 5.66, 1.497),  # 55
    (-24.0, 0.76, None),
    (0.0, 27.97, 1.7725),
    (-18.498, 4.73, None),
    (0.0, 4.73, None),
    (18.498, 27.97, 1.7725),  # 60
    (0.0, 0.76, None),
    (24.0, 5.66, 1.497),
    (-7.545, 2.58, 1.7725),
    (-14.35, 1.23, None),
    (0.0, 1.23, None),  # 65
    (14.35, 2.58, 1.7725),
    (7.545, 5.66, 1.497),
    (-24.0, 0.76, None),
    (0.0, 27.97, 1.7725),
    (-18.498, 5.69, None),  # 70
    (0.0, 2.4, 1.8061),
    (0.0, 5.75, 1.8061),
    (0.0, 2.4, 1.8061),
    (0.0, 0.43, None),
    (28.801, 2.47, 1.883),  # 75
    (-20.886, 2.26, None),
    (-6.857, 0.89, 2.0033),
    (20.112, 7.78, 1.816),
    (-11.502, 1.04, None),
    (0.0, 3.1, 1.618),  # 80
    (-20.637, 4.5, None),
    (0.0, 2.87, 1.76819),
    (0.0, 2.87, None),
    (0.0, 0.67, 1.7682),
    (0.0, 0.1, None),  # 85
    (0.0, 3.07, 1.8061),
    (0.0, 6.16, 1.8061),
    (0.0, 3.07, 1.8061),
    (0.0, 0.28, None),
    (11.494, 2.87, 1.497),  # 90
    (-104.13, 0.29, None),
    (7.204, 2.95, 1.497),
    (8.645, 2.22, None),
    (-33.145, 0.67, 1.69895),
    (6.013, 2.66, None),  # 95
    (13.491, 5.75, 1.83481),
    (-32.666, 6.87, None),
    (0.0, 0.96, 1.52113),
    (0.0, 0.48, None),
    (0.0, 0.67, 1.51633),  # 100
    (0.0, 1.2, None),  # 101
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
