"""Lithography lens with a beam splitter and an aspheric mirror for 157 nm, NA 0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.63  # nm
STOP = 28  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 71.0257  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    16: (0.0, 8.25386e-09, -1.36412e-13, -4.41072e-17, 2.29567e-20, -6.72654e-24, 1.13058e-27, -1.00992e-31, 3.72128e-36),
    25: (0.0, 1.82601e-09, 9.56998e-14, 6.16098e-18, -4.25832e-22, 8.51395e-26, -7.80032e-30, 4.75429e-34, -1.14164e-38),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 6.0, 1.5587),  # 1
    (0.0, 5.9971, None),
    (0.0, 17.8788, 1.5587),
    (-1637.51, 6.8555, None),
    (-601.0743, 19.353, 1.5587),  # 5
    (337.2385, 39.1414, None),
    (372.9672, 35.0514, 1.5587),
    (-444.4615, 17.576, None),
    (-238.7418, 33.508, 1.5587),
    (-374.7892, 1.5026, None),  # 10
    (271.2372, 41.9745, 1.5587),
    (-2141.5952, 85.7471, None),
    (0.0, -64.0738, "mirror"),
    (-218.7966, -30.0, 1.5587),
    (-378.3046, -41.2869, None),  # 15
    (210.2231518757, -30.2428, 1.5587),
    (331.4015, -2.0021, None),
    (-473.092, -15.0066, 1.5587),
    (-138.9426, -25.4542, None),
    (0.0, -91.9338, 1.5587),  # 20
    (0.0, 91.9338, "mirror"),
    (0.0, 1.7156, None),
    (0.0, 6.0, 1.5587),
    (0.0, 23.2891, None),
    (-366.97517046, -23.2891, "mirror"),  # 25
    (0.0, -6.0, 1.5587),
    (0.0, -1.7156, None),
    (0.0, -91.9336, 1.5587),
    (0.0, -68.0, 1.5587),
    (0.0, -1.7156, None),  # 30
    (0.0, -4.4503, 1.5587),
    (0.0, -0.5, None),
    (-379.1353, -21.8077, 1.5587),
    (304.9678, -0.5, None),
    (-94.2814, -17.3319, 1.5587),  # 35
    (-162.6972, -1.08, None),
    (-115.8596, -20.5225, 1.5587),
    (-73.3964, -3.8075, None),
    (-92.235, -42.4471, 1.5587),
    (-218.2297, -1.1466, None),  # 40
    (-155.2317, -5.2755, 1.5587),
    (-656.3405, -1.0, None),
    (0.0, -0.9, 1.5587),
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
