"""Projection lens for a television tube, 142.7 mm, F/1.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2987.261  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-10.8628, 1.23e-08, -7.304e-12, -2.043e-16, 7.12e-20),
    4: (7.4604, 1.244e-07, -6.464e-12, 5.917e-16, -7.741e-20),
    7: (2.5481, -6.974e-08, 1.782e-12, -5.095e-15, 8.943e-19),
    8: (0.3882, -1.54e-07, 1.339e-12, -1.877e-15, 7.944e-19),
    9: (-9.1949, -8.615e-07, 1.643e-10, -2.323e-13, 6.802e-17),
    10: (30.0, -9.108e-07, 1.219e-10, -2.194e-13, 6.44e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (142.442, 15.428, 1.5891),  # 1
    (302.415, 10.548, None),
    (1931.9, 2.444, 1.492),
    (243.67, 53.723, None),
    (155.225, 31.801, 1.5891),  # 5
    (-323.156, 0.414, None),
    (214.78, 18.353, 1.492),
    (1573.431, 57.479, None),
    (210.009, 11.288, 1.492),
    (1020.261, 21.835, None),  # 10
    (-67.039, 5.688, 1.62),
    (0.0, 11.0, 1.3997),
    (0.0, 11.0, 1.5374),  # 13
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
out["f0_over_f1"] = None  # this program cannot calculate it
out["f2_over_f45"] = None  # this program cannot calculate it
print(json.dumps(out))
