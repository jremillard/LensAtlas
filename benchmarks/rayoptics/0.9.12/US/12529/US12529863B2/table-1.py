"""Miniature camera lens, 5 elements, 3.75 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22
    1: (0.145620396, -0.01133467, 0.054343409, 0.0, -0.89025866, 7.714147645, -36.7999294, 99.39775715, -152.268711, 123.4129637, -41.1214772),
    2: (0.0, -0.1179992, 0.433457783, 0.0, -4.3895759, 20.76668616, -57.4543464, 92.83862194, -80.9662938, 29.48502877, 0.0),
    3: (0.0, -0.13501809, -0.05709058, 0.0, 0.607326615, -6.16217177, 25.63995636, -52.6254517, 53.9472389, -22.030157, 0.0),
    4: (0.0, -0.12373895, 0.256068421, 0.0, 0.019980264, -4.15458997, 18.62749118, -40.6885044, 49.71184273, -32.6425428, 9.02562275),
    5: (0.0, -0.17920802, -0.61701149, 0.0, 4.325307599, -13.3809947, 23.59724485, -24.5761773, 14.00519552, -3.34186442, 0.0),
    6: (0.0, -0.01046298, -1.2059514, 0.0, 3.868194588, -7.00000934, 7.998400254, -5.7381048, 2.359881015, -0.41993452, 0.0),
    7: (0.0, 0.168720148, -0.77441729, 0.0, 1.098466354, -0.49866785, -0.34140694, 0.581096492, -0.32880899, 0.088489545, -0.00947),
    8: (-1.27530967, 0.436157739, -0.90789981, 0.0, 1.093987107, -0.83215988, 0.406346352, -0.10872016, 0.008402728, 0.00221863, -0.00037875),
    9: (1.314250859, 0.276795086, -1.07621764, 0.0, 1.568925333, -1.3406384, 0.732594541, -0.26321165, 0.061801784, -0.00877918, 0.000575),
    10: (-0.97994531, -0.34396818, 0.195703871, 0.0, -0.07698649, 0.018431071, -0.00212301, -9.24e-05, 6.44e-05, -7.94e-06, 3.44e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.737, 0.87, 1.5343),  # 1
    (6.408, 0.14, None),
    (19.106, 0.223, 1.6714),
    (4.777, 0.18, None),
    (3.889, 0.32, 1.5343),  # 5
    (4.668, 0.181, None),
    (-10.553, 0.93, 1.5343),
    (-0.939, 0.238, None),
    (-3.675, 0.51, 1.5343),
    (1.228, 0.3, None),  # 10
    (0.0, 0.11, 1.5231),
    (0.0, 0.769, None),  # 12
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
