"""Wide-angle lens, 6 elements, 1.97 mm, f/2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (7.3785, 0.0086436, 0.0019014, -0.0022952, 0.00067952, -7.8105e-05, 0.0, 0.0, 0.0, 0.0),
    2: (-0.84951, 0.059516, 0.047334, -0.060184, 0.076446, -0.042503, 0.0, 0.0, 0.0, 0.0),
    3: (-100.0, -0.11927, -0.29449, 2.2276, -11.242, 33.173, -59.04, 63.012, -37.047, 9.2065),
    4: (47.075, -0.066434, -0.26572, 2.3939, -13.127, 57.38, -164.88, 289.3, -278.81, 113.85),
    6: (-15.304, 0.036003, -0.46737, 3.6125, -22.481, 93.818, -244.22, 381.44, -327.17, 118.81),
    7: (-0.80698, 0.0012649, -0.21587, -1.4325, 10.478, -35.981, 74.24, -90.942, 59.594, -15.506),
    8: (-423.0, 0.0067599, -0.77659, 3.0717, -13.153, 40.815, -79.191, 90.655, -55.559, 13.873),
    9: (-14.218, -0.030425, 0.17226, -0.45444, -0.52357, 5.5484, -12.923, 14.696, -8.4898, 2.0018),
    10: (-8.1381, -0.17201, 0.45894, -0.85771, 1.1423, -0.89483, 0.3323, 0.005501, -0.043288, 0.009593),
    11: (0.93283, -0.051373, 0.052219, -0.039174, -0.078817, 0.27295, -0.34707, 0.23441, -0.0816, 0.011511),
    12: (-100.0, -0.39007, 0.5557, -1.0229, 1.4275, -1.34, 0.81056, -0.29794, 0.059997, -0.0050519),
    13: (-17.616, -0.083548, 0.030249, -0.01203, 0.010203, -0.0080703, 0.00374, -0.00095143, 0.00012382, -6.4592e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.365, 0.375, 1.81),  # 1
    (1.345, 0.914, None),
    (110.756, 0.75, 1.64),
    (-6.072, 0.171, None),
    (0.0, -0.035, None),  # 5
    (3.293, 0.671, 1.54),
    (-1.77, 0.165, None),
    (6.307, 0.28, 1.67),
    (1.627, 0.169, None),
    (2.066, 1.337, 1.54),  # 10
    (-2.513, 0.652, None),
    (250.0, 0.45, 1.66),
    (1.803, 0.33, None),
    (0.0, 0.3, 1.52),
    (0.0, 0.4, None),  # 15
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
