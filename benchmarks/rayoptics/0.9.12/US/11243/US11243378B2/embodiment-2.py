"""Camera lens, 5 elements, 11.662 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.58  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.087906, -0.0005932923, -8.376321e-05, -2.183594e-05, 3.478742e-06, -3.715681e-07, -3.097985e-07, 3.592434e-08),
    2: (0.0, -0.001968761, -0.0002388753, -0.0001423138, -1.208229e-05, 9.620461e-06, 1.158765e-06, -8.192047e-07),
    4: (0.0, 0.02221491, -0.00271363, -0.001276931, 0.0002823248, 0.0002135183, 9.197136e-05, -9.038807e-05),
    5: (0.399185, -0.001907606, -0.004914287, 0.0005424817, 0.0006885047, 0.0005083022, 2.411018e-05, -0.0001865735),
    6: (-1.167994, -0.004135665, -0.004430479, 0.00177357, 0.0007389976, 0.0003951327, -2.502599e-05, -0.0001404232),
    7: (-111.241, -0.0006860344, 0.005026676, 0.0009375325, -0.0004949733, 0.0003101938, 7.492518e-05, -7.801564e-05),
    8: (-6.467702, -0.008823053, 0.003239419, 0.0009125238, 6.698116e-05, -8.18263e-05, -1.058685e-05, 5.312683e-06),
    9: (-106.4059, -0.007890729, 0.001442625, 0.0007466141, 0.0001997526, -4.135951e-05, 5.944844e-06, 8.737307e-07),
    10: (-154.9735, -0.01703669, 0.0028089, 0.0005424852, -8.174098e-05, 8.185805e-05, 6.025003e-06, -5.965039e-06),
    11: (-22.57639, -0.01018989, 0.002776264, -0.0007115205, 0.0001963699, 1.966614e-05, -4.775077e-06, -9.53261e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.795563, 1.894214, 1.6855),  # 1
    (11.10133, 1.306691, None),
    (0.0, 0.2941134, None),
    (-2.96902, 0.3082121, 1.6606),
    (5.077025, 0.0618987, None),  # 5
    (3.483001, 0.736, 1.5352),
    (31.74468, 0.2892055, None),
    (4.129894, 1.115346, 1.6606),
    (-11.4799, 0.5321955, None),
    (-26.4462, 0.316, 1.5352),  # 10
    (6.738203, 0.7317082, None),
    (0.0, 0.3, 1.5168),
    (0.0, 4.015623, None),  # 13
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
# From surface 11, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[10:-1])
print(json.dumps(out))
