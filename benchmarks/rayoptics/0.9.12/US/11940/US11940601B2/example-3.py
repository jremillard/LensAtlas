"""Wide-angle lens, 7 elements, 1.61 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.08  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.0094135, -0.00047063, 1.4499e-05, -1.4538e-07, 0.0, 0.0, 0.0),
    2: (-3.1361, 0.019737, -0.0012855, 0.00066404, 0.0, 0.0, 0.0, 0.0),
    3: (-0.549, 0.035862, -0.03566, 0.0071429, -0.00046674, 0.0, 0.0, 0.0),
    4: (-0.4462, 0.075168, -0.035972, -0.026123, 0.01051, 0.0, 0.0, 0.0),
    7: (-13.28, -0.081683, 1.1106, -19.622, 136.85, -554.7, 1179.3, -1056.2),
    8: (4.8292, -1.689, 9.0594, -35.112, 102.22, -219.68, 301.23, -189.56),
    9: (26.9557, -1.1527, 5.6214, -13.807, 17.944, -0.32134, -27.636, 24.901),
    10: (-142624440.458, 0.24369, -1.3244, 4.9208, -9.5619, 10.238, -4.8944, 0.056962),
    11: (-48.7202, 0.10288, -0.629, 0.8597, -0.41018, 0.0, 0.0, 0.0),
    12: (-10.0147, -0.18816, 0.31001, -0.094153, -1.2404, 2.7052, -2.2269, 0.69344),
    13: (-32.7403, -0.5127, -0.12743, 1.5191, -2.619, 2.1397, -0.83467, 0.12509),
    14: (-0.5527, -0.77726, 0.78521, -0.65592, 0.37022, -0.13772, 0.029857, -0.0028703),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-9.3805, 0.69, 1.54),  # 1
    (3.9849, 0.7608, None),
    (2.9721, 0.5419, 1.54),
    (1.2448, 0.7981, None),
    (3.0009, 0.6461, 1.73),  # 5
    (-49.2211, 0.6354, None),
    (2.4184, 0.6696, 1.55),
    (-1.7984, 0.025, None),
    (-3.7786, 0.28, 1.68),
    (-205.8949, 0.1084, None),  # 10
    (8.0598, 0.4565, 1.55),
    (-4.3735, 0.4299, None),
    (2.5643, 0.4425, 1.54),
    (1.1278, 0.1657, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.64, None),  # 16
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
print(json.dumps(out))
