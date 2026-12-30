"""Projection lens for a television tube, corrected for heat. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 1.87681e-05, -2.5936e-06, 5.81068e-08, -1.92555e-09, -4.42802e-12, 3.823e-13, 0.0, 8.86046e-18),
    2: (0.0, -1.10425e-05, 2.02083e-06, -9.47722e-08, 1.60407e-09, 5.87873e-14, -1.32955e-13, 0.0, 6.46745e-17),
    5: (0.0, -6.70834e-06, -2.61121e-07, 4.43894e-09, -1.29716e-09, 7.4518e-11, -7.39091e-13, 0.0, -5.32993e-17),
    6: (0.0, -1.09845e-05, -9.4734e-07, -1.30142e-07, 2.95619e-09, 1.70295e-11, -5.75044e-13, 0.0, -1.16618e-17),
    7: (0.0, 6.685e-06, -3.94174e-06, 1.90456e-07, -8.51355e-09, 6.89058e-11, 3.78982e-12, 0.0, -1.35098e-15),
    8: (0.0, -2.86167e-05, 3.17981e-06, -1.21156e-07, 1.416e-10, 1.46289e-11, 2.22359e-12, 0.0, -7.48012e-16),
    9: (0.0, -0.000310913, 2.23803e-05, -7.83962e-07, 6.81945e-09, 5.73234e-12, 3.64569e-12, 0.0, -2.0565e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (80.725, 6.5, 1.49383),  # 1
    (124.311, 14.0, None),
    (170.089, 21.0, 1.59142),
    (-91.994, 1.2, None),
    (178.461, 10.5, 1.49383),  # 5
    (267.383, 12.24, None),
    (2719.667, 10.0, 1.49383),
    (-117.583, 27.22, None),
    (-46.187, 4.0, 1.49383),
    (-45.0, 9.24, 1.445),  # 10
    (0.0, 14.1, 1.5656),  # 11
]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
out["f_G1"] = focal_length(build(ROWS[0:2], first=1))
out["f_G2"] = focal_length(build(ROWS[2:4], first=3))
out["f_G34"] = focal_length(build(ROWS[4:8], first=5))
out["f0"] = None  # this program cannot calculate it
print(json.dumps(out))
