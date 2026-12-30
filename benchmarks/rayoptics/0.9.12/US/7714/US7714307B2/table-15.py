"""Mirror lens for extreme ultraviolet lithography, 6 mirrors, NA 0.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 13.0  # nm
STOP = 2
EPD = 1.0  # no value depends on it
DISTANCE = 629.76  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, -8.10492e-10, -2.12812e-15, 2.00734e-20, -2.91712e-25),
    2: (-1.0, 2.52722e-08, 1.84295e-12, 7.68723e-17, 1.92816e-20),
    3: (-1.0, 3.89102e-11, -1.20482e-15, 1.71841e-20, -1.06109e-25),
    4: (-1.0, -8.80709e-10, 4.5218e-14, -8.11355e-19, 5.09977e-24),
    5: (-1.0, 4.19699e-08, 1.54006e-12, 5.41277e-17, 6.47025e-21),
    6: (-1.0, 2.41059e-09, 8.97226e-15, 4.12952e-20, 2.8001e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-502.31, -192.98, "mirror"),  # 1
    (-443.57, 496.91, "mirror"),
    (-1194.91, -590.2, "mirror"),
    (1174.92, 638.2, "mirror"),
    (252.84, -304.93, "mirror"),  # 5
    (379.33, 353.24, "mirror"),  # 6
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
out["bf"] = focus(lens)
print(json.dumps(out))
