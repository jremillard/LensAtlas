"""Miniature camera lens, 6 elements, 5.5 mm, f/1.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0027, -0.0014304, 0.0086937, -0.017385, 0.022318, -0.018171, 0.0093766, -0.0029888, 0.00053601, -4.2198e-05),
    3: (-73.051, -0.019305, 0.018495, -0.012501, 0.013562, -0.017028, 0.013575, -0.0062576, 0.001541, -0.00015763),
    4: (-29.699, -0.064995, 0.061193, -0.024692, 0.018002, -0.03117, 0.032239, -0.017531, 0.004906, -0.0005595),
    5: (-2.6251, -0.046805, 0.060452, -0.055829, 0.11431, -0.18116, 0.17141, -0.093332, 0.027227, -0.003265),
    6: (-99.0, -0.035567, 0.019088, -0.046905, 0.064179, -0.062094, 0.0383, -0.014397, 0.0028259, -0.00019255),
    7: (99.0, -0.060548, 0.02249, -0.055819, 0.081464, -0.087056, 0.060591, -0.025833, 0.0061451, -0.00062619),
    8: (99.0, -0.073371, 0.021583, -0.038994, 0.055579, -0.057388, 0.038509, -0.015642, 0.0035511, -0.00034823),
    9: (99.0, -0.058456, 0.029089, -0.037065, 0.036498, -0.023374, 0.0096348, -0.0024647, 0.00035555, -2.1927e-05),
    10: (99.0, -0.025423, 7.7336e-05, 0.00066994, -0.0021733, 0.00108, -9.5867e-05, -6.6958e-05, 1.9214e-05, -1.4822e-06),
    11: (-5.0926, -0.036454, 0.01353, -0.0034348, -0.0010883, 0.00092497, -0.00020948, 1.9551e-05, -5.4985e-07, -1.1891e-08),
    12: (-3.6149, -0.051822, 0.024423, -0.012209, 0.0042176, -0.0008421, 9.9621e-05, -6.9863e-06, 2.7029e-07, -4.4678e-09),
    13: (-13.0482, -0.032057, 0.011499, -0.003569, 0.00078497, -0.00011952, 1.2161e-05, -7.8491e-07, 2.8887e-08, -4.58e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.711, None),  # 1
    (2.1851, 0.9771, 1.55),
    (8.7953, 0.1428, None),
    (7.1197, 0.2456, 1.67),
    (3.9573, 0.3956, None),  # 5
    (18.0808, 0.5604, 1.54),
    (-88.8219, 0.2018, None),
    (-17.0729, 0.6028, 1.67),
    (-48.1719, 0.4634, None),
    (256.4264, 0.8946, 1.55),  # 10
    (-1.7337, 0.3933, None),
    (-3.1363, 0.5475, 1.54),
    (2.3584, 0.274, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.7912, None),  # 15
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
