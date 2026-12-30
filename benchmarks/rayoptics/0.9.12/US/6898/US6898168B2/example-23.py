"""Blue-laser disc optics with doublet coupling lens, NA 0.85, example 23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 405.0  # nm
STOP = 1  # not given in the patent
EPD = 0.21  # no value depends on it
DISTANCE = 7.23  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (0.699858, -0.00053797, -0.000352488, 5.9579e-05, -1.52115e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-0.683354, 0.0162029, 0.00154908, 0.00289288, -0.000367711, -0.000358222, 0.000148419, 0.000119603, -3.02302e-05, -1.1052e-05),
    5: (-21.704418, 0.308021, -0.639499, 0.585364, -0.215623, -0.000252265, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.531, 1.0, 1.91409),  # 1
    (2.551, 2.1, 1.71548),
    (-5.765, 5.0, None),
    (1.194, 2.65, 1.52491),
    (-0.975, 0.355, None),  # 5
    (0.0, 0.1, 1.6195),  # 6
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


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
