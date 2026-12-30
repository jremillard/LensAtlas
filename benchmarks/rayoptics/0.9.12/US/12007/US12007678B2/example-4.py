"""Projection lens with an image inside, 25 elements, -11.1 mm, f/2.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 35
EPD = 0.55  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-119.1883, 0.0001369435, -6.417622e-07, -1.559801e-08, 1.013066e-10, 2.644644e-12, -1.814145e-14, -7.209171e-17, 1.917689e-19, 5.498971e-22, -5.581196e-23, 1.147253e-24, 1.389968e-26, -1.433909e-28, 6.646756e-31, -1.13898e-32, 8.335797e-35, 0.0, 0.0),
    2: (1.916, 0.000186184, -5.411199e-07, -2.18649e-08, -1.785149e-10, 6.981191e-13, 9.789075e-15, 9.838815e-16, -3.633544e-18, 1.017929e-19, -2.945517e-21, -3.426776e-23, 1.667164e-25, 1.03699e-26, -5.86636e-29, -1.131038e-31, -9.816995e-35, 0.0, 0.0),
    25: (0.0, 0.0, 2.494645e-06, 0.0, -2.343693e-09, 0.0, -5.687602e-13, 0.0, 1.119673e-15, 0.0, -1.570825e-18, 0.0, 1.095639e-21, 0.0, -1.717624e-25, 0.0, -4.243686e-29, 0.0, 4.368049e-33),
    26: (0.0, 0.0, 4.454144e-06, 0.0, -2.770878e-09, 0.0, -2.476486e-13, 0.0, 1.232995e-16, 0.0, 6.907288e-21, 0.0, 1.22755e-22, 0.0, 2.407175e-26, 0.0, -4.047153e-29, 0.0, 6.352225e-33),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-160.995, 7.67, 1.50919),  # 1
    (153.518, 15.67, None),
    (108.418, 3.91, 1.83481),
    (43.363, 19.45, None),
    (169.564, 3.27, 1.83481),  # 5
    (40.332, 21.92, None),
    (-67.728, 2.86, 1.497),
    (127.478, 31.94, None),
    (346.143, 10.63, 1.883),
    (-116.37, 0.1, None),  # 10
    (138.604, 9.63, 1.883),
    (1455.342, 66.75, None),
    (102.04, 9.79, 1.618),
    (-64.598, 7.64, None),
    (-46.672, 2.17, 1.738),  # 15
    (165.292, 4.13, None),
    (-121.882, 2.89, 1.86966),
    (171.254, 2.9, None),
    (321.653, 14.39, 1.497),
    (-50.482, 3.66, None),  # 20
    (299.58, 13.98, 1.437),
    (-71.074, 2.16, None),
    (-182.412, 6.72, 1.437),
    (-97.468, 1.85, None),
    (-4153.025, 8.09, 1.58699),  # 25
    (-123.877, 162.01, None),
    (0.0, 13.47, 1.83481),
    (-136.754, 37.8, None),
    (-179.259, 4.96, 1.738),
    (148.296, 9.59, None),  # 30
    (-506.982, 11.42, 1.83481),
    (-95.893, 53.24, None),
    (-111.382, 5.34, 1.437),
    (-76.097, 113.91, None),
    (0.0, 33.67, None),  # 35
    (276.676, 5.88, 1.48749),
    (-125.639, 1.01, None),
    (336.958, 6.8, 1.437),
    (-81.242, 3.84, None),
    (-69.628, 2.09, 1.738),  # 40
    (389.006, 16.04, None),
    (56.293, 12.88, 1.437),
    (-436.037, 0.69, None),
    (-273.783, 3.5, 1.738),
    (69.077, 11.0, None),  # 45
    (431.517, 7.68, 1.437),
    (-153.342, 5.78, None),
    (193.157, 5.1, 1.86966),
    (1328.802, 15.91, None),
    (-518.2, 7.02, 1.86966),  # 50
    (-114.172, 15.0, None),
    (0.0, 70.0, 1.5168),
    (0.0, 30.17, None),  # 53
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
