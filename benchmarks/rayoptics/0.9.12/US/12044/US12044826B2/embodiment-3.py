"""Miniature camera lens, 5 elements, 5.19 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.1666, 0.0042634, 0.0043203, -0.0067179, 0.011058, -0.011084, 0.0072856, -0.0035303, 0.0012177, -0.00022342),
    3: (11.5647, -0.032952, 0.021367, -0.016887, 0.030235, -0.057685, 0.072238, -0.055387, 0.023496, -0.0042289),
    4: (60.4234, -0.06109, 0.053677, 0.0056781, -0.077984, 0.1415, -0.15966, 0.11304, -0.044835, 0.0074838),
    5: (8.2079, -0.037403, 0.053245, -0.047809, 0.16208, -0.42082, 0.61975, -0.51928, 0.23371, -0.043813),
    6: (99.0, -0.055091, 0.0057193, -0.028144, 0.063125, -0.10533, 0.10126, -0.051896, 0.010869, 0.00026386),
    7: (16.5401, -0.045913, -0.011094, 0.043449, -0.097687, 0.12504, -0.097741, 0.04598, -0.012002, 0.0013458),
    8: (-54.3418, -0.0052874, -0.007475, 0.0068537, -0.0070533, 0.0036809, -0.0010805, 0.00018294, -1.6534e-05, 6.1629e-07),
    9: (-0.408, 0.011685, -0.0092207, 0.0079943, -0.0059421, 0.0023824, -0.00052122, 6.4028e-05, -4.189e-06, 1.1436e-07),
    10: (-6.5322, -0.087255, 0.037498, -0.01502, 0.0046126, -0.00086859, 9.8214e-05, -6.5687e-06, 2.403e-07, -3.71e-09),
    11: (-99.0, 0.0099166, -0.013672, 0.0049745, -0.0010888, 0.00015902, -1.5697e-05, 9.9399e-07, -3.5839e-08, 5.5252e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.4243, None),  # 1
    (1.9925, 0.7035, 1.55),
    (8.7275, 0.1608, None),
    (10.8999, 0.263, 1.67),
    (4.1341, 0.5505, None),  # 5
    (-16.9244, 0.6135, 1.57),
    (-7.2243, 0.824, None),
    (9.7352, 0.7344, 1.55),
    (-5.2667, 1.0895, None),
    (-1.756, 0.4, 1.54),  # 10
    (-589.7109, 0.2747, None),
    (0.0, 0.2963, 1.52),
    (0.0, 0.2299, None),  # 13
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
print(json.dumps(out))
