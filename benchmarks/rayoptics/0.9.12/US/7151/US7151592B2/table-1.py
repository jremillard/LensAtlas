"""Lithography lens with six mirrors for extreme ultraviolet light, NA 0.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.0  # no value depends on it
DISTANCE = 723.7539  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0232, 2.3506e-09, -5.2889e-14, 1.1199e-18, -2.2037e-23, 4.1964e-28),
    3: (-207.7484, 1.028e-09, 2.5446e-14, 6.3412e-18, -2.2982e-21, 3.2649e-25),
    4: (-3.9282, 1.0123e-10, 8.1343e-17, -1.5369e-20, 3.5192e-25, -3.4955e-30),
    5: (0.1886, 1.9835e-11, -1.8278e-16, 2.1374e-21, -1.4503e-26, 5.3855e-32),
    6: (0.9822, -1.3413e-08, 9.1993e-13, -2.2661e-17, -5.9605e-22, 2.6224e-25),
    7: (0.0814, -2.4749e-11, -5.9262e-17, -1.287e-23, -1.407e-26, 6.3467e-31),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-643.5439, -192.7897, "mirror"),  # 1
    (0.0, -99.434, None),
    (-2742.4833, 706.8599, "mirror"),
    (-2850.868, -644.4521, "mirror"),
    (1471.844, 971.062, "mirror"),  # 5
    (252.1454, -475.4847, "mirror"),
    (558.1165, 510.4847, "mirror"),  # 7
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
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
