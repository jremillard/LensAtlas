"""Miniature camera lens, 6 elements, 2.5 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.67454196, 0.027537468, 0.05587626, -0.1775218, 0.26356089, -0.340305, 0.0, 0.0),
    2: (9895.9314, 0.057156313, -0.092176852, 0.17274708, -0.39798378, 0.27483387, 0.0, 0.0),
    4: (3530.034, 0.11256785, 0.10175697, -0.18262655, 0.058771633, 0.41058708, 0.0, 0.0),
    5: (-1.49448607, 0.11146134, 0.27786354, 0.19058188, -1.9515314, 4.8736568, 0.0, 0.0),
    6: (106.19146, -0.13215132, -0.21854063, 0.41082384, -0.69887362, -0.78187424, 0.0, 0.0),
    7: (177.56846, -0.22599453, -0.21212903, 0.11272842, -0.66488263, -0.22643419, 0.0, 0.0),
    8: (3765.2905, -0.43132127, -0.34079704, 0.27238194, 0.060902873, -1.3238089, 0.0, 0.0),
    9: (-1809.1728, -0.38490478, -0.15434747, 0.081345356, 0.13560885, -0.25558542, 0.0, 0.0),
    10: (225.03251, -0.13130069, -0.25807345, 1.6147425, -5.4272442, 9.0797962, -7.6982142, 2.0240113),
    11: (-5.6623408, -0.16365793, 0.018278324, 0.59374433, -0.60736285, -0.16928988, 0.36307309, -0.10332873),
    12: (-2.9894736, -0.56719881, 0.74284723, -0.72618911, 0.25432263, 0.058013592, 0.076966443, -0.080726493),
    13: (-13.553001, -0.29341391, 0.36179656, -0.31675505, 0.16971564, -0.062294276, 0.014875286, -0.0016529661),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.1728, 0.4027, 1.544),  # 1
    (-92.4939, 0.0601, None),
    (0.0, 0.0107, None),
    (46.5614, 0.1715, 1.65),
    (2.3593, 0.1447, None),  # 5
    (6.848, 0.4232, 1.544),
    (-10.4584, 0.0942, None),
    (52.7064, 0.17, 1.65),
    (83.697, 0.1875, None),
    (77.9529, 0.4781, 1.544),  # 10
    (-0.9407, 0.2083, None),
    (-1.4821, 0.2058, 1.544),
    (1.2447, 0.25, None),
    (0.0, 0.25, 1.517),
    (0.0, 0.1511, None),  # 15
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[12:-1])
print(json.dumps(out))
