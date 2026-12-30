"""US6903343B2: Folded telescope of a laser range finder, 110 mm, F/1.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 1570.0  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.71138, 7.81079515e-09, -8.67331508e-12, 7.68734099e-15, -2.08584022e-18),
    3: (0.0, 3.08940027e-07, 4.75218291e-10, -2.88647494e-12, 6.84051841e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 76.2, None),  # 1
    (-236.797214, -68.58, "mirror"),
    (-414.972972, 43.18, "mirror"),
    (88.9, -40.64, "mirror"),
    (0.0, 42.60342, "mirror"),  # 5
    (17.8988555, 2.54, 3.476107),
    (20.3283619, 10.22858, None),
    (0.0, -19.05, "mirror"),
    (0.0, 57.16016, "mirror"),
    (12.5359952, 2.54, 3.476107),  # 10
    (18.5596756, 8.85037143, None),
    (0.0, 0.508, 1.745889),
    (0.0, 1.016, None),  # 13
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
out["image"] = focus(lens)
print(json.dumps(out))
