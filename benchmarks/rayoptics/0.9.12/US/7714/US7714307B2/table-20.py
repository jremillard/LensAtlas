"""Mirror lens for extreme ultraviolet lithography, 6 mirrors, NA 0.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 13.5  # nm
STOP = 2
EPD = 1.0  # no value depends on it
DISTANCE = 599.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, 1.27808e-09, -7.70834e-15, 1.08806e-19, 1.44611e-24, -1.32003e-28),
    2: (-1.0, 1.28858e-10, -3.0439e-15, -1.03997e-19, 7.79798e-25, 0.0),
    3: (-1.0, 4.99689e-09, -7.16941e-14, 2.40645e-17, -2.97337e-21, 1.48591e-25),
    4: (-1.0, -2.8319e-08, 6.48095e-13, -6.87654e-18, 2.16269e-23, 8.53426e-29),
    5: (-1.0, 1.56374e-08, 4.00468e-13, -1.32774e-18, 3.49147e-22, -2.6191e-25),
    6: (-1.0, 2.13882e-09, 7.73607e-15, 3.27542e-20, 3.54263e-25, -1.24655e-30),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-11649.62807, -420.38, "mirror"),  # 1
    (756.22, 450.22, "mirror"),
    (382.51, -397.23, "mirror"),
    (358.48, 786.6, "mirror"),
    (368.18, -328.61, "mirror"),  # 5
    (401.58, 346.62, "mirror"),  # 6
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
