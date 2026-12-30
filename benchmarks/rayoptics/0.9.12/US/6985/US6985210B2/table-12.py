"""Lithography lens with six mirrors for extreme ultraviolet light, NA 0.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.0  # no value depends on it
DISTANCE = 557.6116  # of the object

ASPHERES = {  # surface: K, A6, A8, A10
    1: (441.00807, -3.49916e-16, 1.27478e-19, -3.37021e-25),
    2: (-5.032907, -6.95852e-15, -7.53236e-20, -2.74751e-24),
    3: (0.913039, -1.601e-15, -9.5385e-20, 1.30729e-26),
    4: (0.038602, 2.48925e-18, -5.29046e-24, -4.37117e-31),
    5: (7.253316, -5.70008e-13, -9.32236e-17, -6.09046e-21),
    6: (0.150957, 1.30822e-15, 1.86627e-20, 5.08158e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6308.7502365781, -473.5521, "mirror"),  # 1
    (1111.9512520571, 664.0351, "mirror"),
    (530.2845506899, -589.6543, "mirror"),
    (924.6673509205, 1073.4448, "mirror"),
    (371.6532623723, -276.2668, "mirror"),  # 5
    (355.8262998335, 335.2668, "mirror"),  # 6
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
                coefs=[0.0, 0.0, *terms],  # starts with r^2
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
