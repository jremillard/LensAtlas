"""Camera lens, 7 elements, 4.095 mm, f/1.604. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 6
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-0.18769, -6.3089e-05, -1.8101e-05, 3.967e-06, -4.1549e-07, 2.5257e-08, -9.1236e-10, 1.9234e-11, -2.1685e-13, 1.0002e-15),
    4: (25.84, 0.00015472, 1.0812e-05, -1.8402e-06, 2.2945e-07, -1.775e-08, 8.9122e-10, -2.8425e-11, 5.2312e-13, -4.2051e-15),
    13: (0.0, -0.0013427, -2.4857e-05, -6.9004e-08, 7.6778e-07, -1.3077e-07, 1.1284e-08, -5.507e-10, 1.4501e-11, -1.577e-13),
    14: (0.0, -0.0010814, -2.1229e-05, 5.5042e-06, -3.5547e-07, 1.5014e-08, -3.761e-10, 5.4377e-12, -4.3276e-14, 1.5214e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.596, 1.462, 1.883),  # 1
    (5.395, 6.012, None),
    (-8.616, 9.007, 1.7504),
    (-68.469, 0.05, None),
    (19.112, 1.817, 1.883),  # 5
    (-20.731, 3.312, None),
    (8.229, 3.951, 1.4378),
    (-12.828, 0.05, None),
    (19.333, 1.823, 1.497),
    (-7.047, 0.0, None),  # 10
    (-7.047, 0.612, 1.8081),
    (409.423, 1.837, None),
    (-2739332.523, 3.849, 1.5267),
    (5735918.248, 0.5, None),
    (0.0, 0.4, 1.5233),  # 15
    (0.0, 2.172, None),  # 16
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
