"""Lens with mirror for 157 nm wafer scanners, NA 0.65, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.6  # nm
STOP = 22
EPD = 1.0  # no value depends on it
DISTANCE = 20.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -5.40343e-09, 2.56808e-13, 2.90465e-18, -4.27034e-23),
    6: (0.0, 6.22527e-09, 6.49449e-14, -5.06658e-19, 3.5749e-25),
    7: (0.0, 9.43076e-09, 2.56514e-13, 3.03718e-18, 2.42059e-22),
    11: (0.0, 9.43076e-09, 2.56514e-13, 3.03718e-18, 2.42059e-22),
    12: (0.0, 6.22527e-09, 6.49449e-14, -5.06658e-19, 3.5749e-25),
    16: (0.0, 6.09993e-09, 7.65145e-14, 8.40211e-19, 1.38482e-23),
    19: (0.0, 4.81334e-09, 2.66384e-14, -1.49214e-18, 2.65666e-23),
    21: (0.0, -2.70625e-08, -1.30088e-13, 1.21888e-19, -4.49102e-22),
    26: (0.0, -4.63518e-09, -3.81221e-13, 1.50702e-17, -4.89031e-22),
    30: (0.0, -1.95812e-07, 2.41786e-11, -2.01056e-14, 1.42658e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 10.0, 1.56),  # 1
    (0.0, 18.0, None),
    (-372.4839, 19.2, 1.56),
    (2824.40505, 107.691386, None),
    (441.56209, 38.0, 1.56),  # 5
    (-467.54839, 632.035292, None),
    (-181.16467, 24.0, 1.56),
    (-2171.42736, 34.435069, None),
    (-295.94748, -34.435069, "mirror"),
    (-2171.42736, -24.0, 1.56),  # 10
    (-181.16467, -632.035292, None),
    (-467.54839, -38.0, 1.56),
    (441.56209, -8.6, None),
    (0.0, 410.0, "mirror"),
    (0.0, -96.164001, "mirror"),  # 15
    (-248.89382, -40.0, 1.56),
    (-270.80367, -211.283468, None),
    (-1633.27164, -50.0, 1.56),
    (439.76407, -84.131385, None),
    (-187.72487, -42.0, 1.56),  # 20
    (-508.63497, -38.738249, None),
    (0.0, -19.402019, None),
    (-312.4216, -30.0, 1.56),
    (-545.38881, -68.496963, None),
    (-133.13377, -40.0, 1.56),  # 25
    (-678.53406, -2.925194, None),
    (-186.0022, -35.0, 1.56),
    (-305.2879, -0.1, None),
    (-145.48941, -46.223784, 1.56),
    (4767.12784, -6.0, None),  # 30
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
out["magnification"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))
