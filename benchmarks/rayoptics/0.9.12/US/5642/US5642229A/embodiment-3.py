"""Projection lens for a television tube, 140.4 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2842.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.213016, -6.41063e-08, 1.53266e-11, -1.60825e-15, -5.43699e-20),
    2: (-0.8361, 3.52582e-08, 2.38226e-11, -1.44051e-15, 1.03066e-20),
    9: (24.450671, -8.19025e-07, 2.86889e-11, -3.15062e-15, 3.39824e-18),
    10: (10.829816, -9.59246e-07, 1.41235e-10, -1.48134e-14, 3.09364e-18),
    11: (-3.207069, -1.31928e-06, -2.73353e-10, 6.29674e-14, -2.7791e-17),
    12: (30.0, -9.89156e-07, -3.70784e-10, 6.84706e-14, -1.41281e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (145.505, 8.471, 1.492),  # 1
    (180.555, 28.827, None),
    (-215.094, 4.168, 1.5168),
    (-299.074, 28.636, None),
    (102.154, 35.356, 1.5891),  # 5
    (-1015.77, 0.1, None),
    (455.119, 14.388, 1.5168),
    (-3559.558, 18.832, None),
    (-327.532, 11.771, 1.492),
    (-231.428, 27.247, None),  # 10
    (184.629, 11.859, 1.492),
    (348.651, 20.845, None),
    (-68.268, 4.0, 1.5168),
    (-95.0, 7.0, None),
    (-95.0, 3.5, 1.62),  # 15
    (0.0, 15.0, 1.3997),
    (0.0, 7.0, 1.5374),  # 17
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
out["bf"] = focus(lens)
out["p1_over_p0"] = None  # this program cannot calculate it
print(json.dumps(out))
