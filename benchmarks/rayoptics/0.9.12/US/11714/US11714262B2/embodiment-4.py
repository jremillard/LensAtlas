"""Camera lens, 5 elements, 3.294 mm, f/2.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-12.247, 0.097552, 0.62937, -9.6447, 74.553, -358.23, 1084.8, -2009.1, 2076.8, -917.56),
    2: (473.61, -0.6417, 3.6662, -22.413, 92.395, -255.16, 465.83, -535.52, 349.26, -98.199),
    3: (-99.0, -0.12014, -0.99078, 2.9379, -5.1927, 0.17152, 24.599, -50.459, 41.541, -12.639),
    4: (-98.79, 0.066436, -0.80274, 2.796, -6.772, 11.163, -11.566, 7.3503, -2.7747, 0.51404),
    5: (-13.733, -0.54504, 5.4832, -21.597, 52.118, -82.792, 87.151, -58.756, 23.012, -3.9873),
    6: (-23.973, -0.19557, 1.9805, -5.159, 5.1194, 0.94201, -6.8101, 6.3539, -2.6042, 0.41474),
    7: (-6.4085, 0.16978, -1.0057, 3.6857, -7.6347, 9.5976, -7.535, 3.5991, -0.95734, 0.10879),
    8: (-0.092366, 0.37504, -1.2052, 2.8921, -3.4123, 2.262, -0.89831, 0.21297, -0.027832, 0.0015428),
    9: (-150.0, -0.39758, -0.031943, 0.44211, -0.36734, 0.14434, -0.030686, 0.0033659, -0.0001399, -1.5102e-06),
    10: (-5.0232, -0.25077, 0.22969, -0.18174, 0.11588, -0.051794, 0.014835, -0.0025743, 0.00024597, -9.91435e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.136, 1.453, 1.5444),  # 1
    (19.709, 0.145, None),
    (1.951, 0.2, 1.67),
    (1.853, 0.277, None),
    (-2.18, 0.2, 1.67),  # 5
    (-3.115, 0.03, None),
    (3.482, 0.488, 1.5444),
    (-1.952, 0.379, None),
    (4.324, 0.315, 1.5346),
    (0.858, 0.364, None),  # 10
    (0.0, 0.21, 1.5168),
    (0.0, 0.338, None),  # 12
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
