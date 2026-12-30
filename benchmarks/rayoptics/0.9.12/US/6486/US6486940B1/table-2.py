"""Lithography lens with a beam splitter and an aspheric mirror for 193 nm, NA 0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.3  # nm
STOP = 28  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 71.0257  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    16: (0.0, 3.60293e-09, -4.18487e-13, -4.80164e-17, 1.86225e-20, -5.22691e-24, 8.72143e-28, -7.89947e-32, 2.97093e-36),
    25: (0.0, 1.74269e-09, 1.17255e-13, 6.94898e-18, -2.48358e-22, 7.1058e-26, -5.8668e-30, 3.49595e-34, -6.83625e-39),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 6.0, 1.5602),  # 1
    (0.0, 6.0014, None),
    (0.0, 17.8788, 1.5602),
    (-1637.51, 9.1702, None),
    (-433.0968, 29.3027, 1.5602),  # 5
    (2598.0412, 28.9382, None),
    (-5578.3482, 29.8579, 1.5602),
    (-382.9273, 16.6017, None),
    (-189.0676, 18.0, 1.5602),
    (-239.8621, 1.5014, None),  # 10
    (259.603, 37.8249, 1.5602),
    (-2163.768, 86.0743, None),
    (0.0, -64.0738, "mirror"),
    (-200.8102, -28.2406, 1.5602),
    (-363.2248, -48.516, None),  # 15
    (173.5734432632, -30.2428, 1.5602),
    (215.5519, -2.0011, None),
    (-718.0642, -12.106, 1.5602),
    (-142.9228, -23.8197, None),
    (0.0, -91.0, 1.5602),  # 20
    (0.0, 91.0, "mirror"),
    (0.0, 1.7156, None),
    (0.0, 6.0, 1.5602),
    (0.0, 25.1737, None),
    (-346.6492879824, -25.1737, "mirror"),  # 25
    (0.0, -6.0, 1.5602),
    (0.0, -1.7156, None),
    (0.0, -91.0, 1.5602),
    (0.0, -68.0, 1.5602),
    (0.0, -1.7156, None),  # 30
    (0.0, -4.4503, 1.5602),
    (0.0, -0.5, None),
    (-366.1837, -22.613, 1.5014548),
    (259.6264, -0.5, None),
    (-85.8999, -19.0232, 1.5014548),  # 35
    (-176.3075, -0.5, None),
    (-86.4495, -15.3239, 1.5014548),
    (-64.6738, -5.518, None),
    (-100.7188, -31.1363, 1.5014548),
    (-180.9651, -1.2329, None),  # 40
    (-138.0675, -5.2755, 1.5014548),
    (-502.9595, -1.0, None),
    (0.0, -0.9, 1.5602),
    (0.0, -2.3, None),  # 44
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


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
