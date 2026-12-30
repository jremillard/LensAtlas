"""Wide-angle lens, 6 elements, 2.08 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-4.8709, -0.00040867, -0.00011601, 5.319e-06, -1.6547e-08, -1.2795e-09, 0.0, 0.0),
    4: (-6.5747, -0.0015888, -1.8703e-05, 6.2157e-06, -3.109e-07, 6.6786e-09, 0.0, 0.0),
    5: (-20.868, 0.0084982, -0.0034039, 0.00056649, -6.6654e-05, 0.0, 0.0, 0.0),
    6: (-20.448, -0.034281, 0.025412, -0.019514, 0.0084644, -0.0016439, 0.0, 0.0),
    8: (73.377, -0.0015568, -0.025511, 0.014269, -0.0069753, 0.0012864, 7.7638e-05, 0.0),
    9: (-2.7815, -0.073535, 0.06978, -0.049217, 0.021134, -0.0055859, 0.0006476, 0.0),
    10: (1.516, -0.050187, 0.044649, -0.027201, 0.014724, -0.0059481, 0.0013935, -0.00013724),
    11: (-6.6551, -0.050873, 0.019916, -0.011409, 0.0088402, -0.0045391, 0.0013704, -0.00016007),
    12: (99.0, -0.138, 0.04483, -0.01925, 0.0084934, -0.0025098, 0.00041074, -2.7093e-05),
    13: (-11.468, -0.063132, 0.019403, -0.0052909, 0.0010358, -0.00013195, 9.5945e-06, -2.8593e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (23.284, 2.45, 1.804),  # 1
    (4.463, 4.873, None),
    (-5.906, 2.976, 1.614),
    (-4.196, 1.187, None),
    (10.282, 2.519, 1.544),  # 5
    (-2.81, -0.098, None),
    (0.0, 0.296, None),
    (18.607, 0.45, 1.661),
    (2.214, 0.157, None),
    (3.777, 1.481, 1.544),  # 10
    (-2.746, 1.159, None),
    (33.588, 0.6, 1.642),
    (2.653, 0.5, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.418, None),  # 15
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
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
