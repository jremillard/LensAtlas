"""Miniature camera lens, 6 elements, 2.56 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.5792343, 0.026281365, 0.061121051, -0.15358872, 0.27243154, -0.340305, 0.0, 0.0),
    2: (-49951.694, 0.055595904, -0.089145166, 0.18617757, -0.3690805, 0.23582241, 0.0, 0.0),
    4: (3449.851, 0.10687129, 0.092223497, -0.17986487, 0.044971386, 0.41784859, 0.0, 0.0),
    5: (-0.71273094, 0.11093841, 0.27052165, 0.19346095, -1.8564388, 4.8815814, 0.0, 0.0),
    6: (110.26853, -0.12979162, -0.22013747, 0.41905457, -0.66840366, -0.51648927, 0.0, 0.0),
    7: (188.04924, -0.2297261, -0.21764278, 0.10016369, -0.66727335, -0.10563843, 0.0, 0.0),
    8: (4591.5627, -0.42864456, -0.34799313, 0.26490316, 0.073999672, -1.2948185, 0.0, 0.0),
    9: (-2763.8508, -0.38580736, -0.14543055, 0.08279084, 0.1203301, -0.27301405, 0.0, 0.0),
    10: (-172309.49, -0.13095266, -0.26064343, 1.6189501, -5.430744, 9.0639357, -7.6925429, 2.032723),
    11: (-5.130657, -0.16269217, 0.020474092, 0.59619007, -0.60050001, -0.16672679, 0.36323378, -0.10480502),
    12: (-2.6941136, -0.56759533, 0.75073136, -0.70859794, 0.25086129, 0.054305135, 0.077119126, -0.08054111),
    13: (-13.871796, -0.2932659, 0.36435729, -0.3168793, 0.16974334, -0.062354568, 0.014843511, -0.0016336353),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.1771, 0.3596, 1.544),  # 1
    (98.0343, 0.06, None),
    (0.0, 0.0538, None),
    (47.5033, 0.1906, 1.65),
    (2.4202, 0.1315, None),  # 5
    (6.926, 0.4741, 1.544),
    (-10.5056, 0.0677, None),
    (-95.2724, 0.1727, 1.65),
    (-47.9191, 0.1986, None),
    (98.3353, 0.4778, 1.544),  # 10
    (-0.9304, 0.1994, None),
    (-1.4548, 0.2179, 1.544),
    (1.2366, 0.25, None),
    (0.0, 0.25, 1.517),
    (0.0, 0.1638, None),  # 15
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
