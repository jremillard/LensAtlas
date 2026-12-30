"""Projection lens, 15 elements, 6.02 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-1.0, -2.49873e-05, 1.73214e-05, -1.04562e-07, -3.67467e-08, 2.40061e-09, -8.19501e-11, 1.6803e-12, -2.02676e-14, 1.27796e-16, -2.91224e-19),
    2: (-1.77066, 0.000164543, -3.0256e-05, 1.44744e-07, 3.58884e-08, 1.43962e-09, -1.35644e-10, 3.50751e-12, -6.99267e-14, 1.41782e-15, -1.34186e-17),
    3: (68.0308, 7.11054e-05, -3.61223e-06, -5.41818e-08, 1.51511e-08, 6.54628e-12, -1.02029e-11, 1.10537e-14, 1.83718e-15, -9.31306e-19, 1.39157e-19),
    4: (-1.0, -0.000146529, 5.13432e-05, -3.83077e-07, -1.53647e-07, 1.328e-08, -6.4765e-10, 1.90096e-11, -2.30905e-13, 0.0, 0.0),
    14: (0.0, 0.0, -2.73033e-05, 0.0, 6.00516e-08, 0.0, -1.9781e-10, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 0.0, -2.99199e-05, 0.0, 6.97797e-08, 0.0, -3.94212e-10, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-65.2618, 5.0, 1.49),  # 1
    (29.6574, 8.7904, None),
    (745.4079, 5.0, 1.49),
    (-229.5254, 8.2048, None),
    (160.6157, 3.0, 1.83),  # 5
    (24.7209, 15.3739, None),
    (-36.9598, 3.0, 1.62),
    (277.5249, 3.9725, None),
    (133.101, 8.6584, 1.74),
    (-62.9038, 80.9756, None),  # 10
    (28.9689, 4.0, 1.73),
    (101.8383, 1.0015, None),
    (0.0, 10.5, None),
    (89.505, 3.1, 1.53),
    (48.8754, 3.3155, None),  # 15
    (37.859, 2.4019, 1.83),
    (17.881813, 7.9966, 1.5),
    (-16.520084, 1.6, 1.83),
    (49.692488, 0.2, None),
    (29.479303, 9.2186, 1.5),  # 20
    (-15.596432, 1.6, 1.83),
    (-26.136182, 0.9927, None),
    (77.272679, 1.6, 1.83),
    (22.175587, 8.981, 1.5),
    (-65.383445, 0.2, None),  # 25
    (39.636394, 7.7323, 1.49),
    (-51.19072, 26.3842, None),
    (0.0, 1.05, 1.51),
    (0.0, 1.1, None),  # 29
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
