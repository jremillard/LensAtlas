"""Wide-angle lens, 3 elements, 1.33 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.066  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-4.9763058, -0.042367973, 0.14497694, -0.07765357, 0.018068285, 0.0033270912, -0.00081434479, -0.00037024281, 1.3074683e-06, 4.9775587e-05, 3.1008003e-05, 1.5108521e-05, 7.0632621e-06, 3.196659e-06, 1.2137519e-06, 4.334126e-08, -5.1727597e-07, -7.2178181e-07, -8.0319765e-07),
    4: (-287419530000.0, -0.058316926, 0.27084366, -0.37728729, 0.25045865, 0.32336793, 0.33790629, -0.88222175, -6.3274101, -3.9491495, 32.89382, -3.4452442, -54.844271, 63.386739, -22.71849, -14.02231, 0.0, 0.0, 0.0),
    6: (-1.0, 0.015133819, -0.33460549, -0.11774542, -0.29815848, 0.18447018, 0.98178451, 2.0553115, 2.8039557, -7.5442924, -2.6839214, -17.734557, 38.903926, -52.373295, 57.798592, 0.0, 0.0, 0.0, 0.0),
    7: (-0.68966835, 0.01300654, 0.085479187, -0.27829078, 0.13500143, 0.16613321, -0.014116291, -0.17090453, 0.045165148, -0.0041540494, 0.00074283699, -0.0023770629, -0.012236581, -0.0013826911, 0.0086486051, 0.0054458071, 0.0059562774, -0.0010645548, -0.0037513514),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (169.0929, 1.0004, 1.804),  # 1
    (2.7735, 1.55, None),
    (2.9104, 2.0, 1.67746),
    (100.0, 0.12, None),
    (0.0, 0.2068, None),  # 5
    (-2.721, 1.5024, 1.53391),
    (-0.8632, 0.5, None),
    (0.0, 0.5, 1.5168),
    (0.0, 1.2729, None),  # 9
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
print(json.dumps(out))
