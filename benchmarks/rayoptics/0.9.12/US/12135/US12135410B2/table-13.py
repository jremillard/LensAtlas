"""Wide-angle lens, 6 elements, 2.16 mm, f/2.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (-98.9985, 0.11304, -0.10688, 0.21876, -0.4283, 0.61949, -0.64647, 0.48975, -0.27065, 0.10883, -0.03144, 0.0063443, -0.0008476, 6.7263e-05, -2.3973e-06),
    2: (-98.802, 0.16065, -0.23367, 1.9052, -8.1627, 21.303, -37.511, 46.056, -40.052, 24.802, -10.864, 3.2885, -0.65436, 0.077003, -0.0040601),
    3: (-82.105, 0.1583, 0.20453, -1.9015, 10.418, -46.121, 156.73, -394.2, 715.77, -924.86, 838.44, -520.12, 210.1, -49.773, 5.2458),
    4: (-11.9632, 0.21997, -5.5728, 107.57, -1191.0, 8672.5, -43869.0, 158640.0, -415970.0, 792710.0, -1087200.0, 1045800.0, -669580.0, 256330.0, -44392.0),
    6: (-14.8982, 0.041606, -3.5662, 125.02, -3300.0, 61666.0, -800440.0, 7243300.0, -46058000.0, 206250000.0, -644800000.0, 1372200000.0, -1886000000.0, 1500400000.0, -520350000.0),
    7: (0.6439, 0.18473, -3.5838, 43.87, -371.86, 2188.8, -9079.7, 26997.0, -58144.0, 90778.0, -101620.0, 79402.0, -41055.0, 12602.0, -1735.5),
    8: (-92.0069, 0.054695, -2.1565, 15.566, -77.602, 279.12, -728.21, 1388.5, -4944.0, 1992.8, -1475.1, 765.59, -263.58, 53.892, -4.9355),
    9: (-6.2359, -0.046547, -0.37655, 1.7492, -5.324, 12.742, -23.417, 32.263, -33.007, 24.867, -13.579, 5.2137, -1.3309, 0.20221, -0.013795),
    10: (-10.2698, 0.036071, -0.054127, -0.40999, 2.436, -6.7826, 11.857, -14.034, 11.595, -6.7559, 2.7602, -0.77226, 0.14051, -0.014916, 0.00069669),
    11: (-1.04, 0.28916, -0.74394, 1.5006, -2.3651, 2.9183, -2.8059, 2.106, -1.2443, 0.58151, -0.2119, 0.057671, -0.010861, 0.001243, -6.4349e-05),
    12: (-1.0216, -0.057165, -0.48316, 1.0145, -1.3865, 1.4329, -1.1204, 0.65102, -0.27769, 0.086096, -0.019118, 0.002958, -0.0003027, 1.841e-05, -5.0398e-07),
    13: (-1.0004, -0.53965, 0.40453, -0.2865, 0.18434, -0.098764, 0.040836, -0.012574, 0.0028449, -0.00046891, 5.5504e-05, -4.5895e-06, 2.5144e-07, -8.1964e-09, 1.2028e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-7.8583, 0.4755, 1.55),  # 1
    (8.4136, 0.1583, None),
    (3.1996, 0.2963, 1.55),
    (4.2049, 0.3731, None),
    (0.0, 0.0296, None),  # 5
    (18.4321, 0.9117, 1.55),
    (-1.461, 0.1, None),
    (7.8908, 0.24, 1.68),
    (2.9456, 0.3207, None),
    (-5.8814, 1.2799, 1.55),  # 10
    (-0.9564, 0.1, None),
    (1.6053, 0.4685, 1.67),
    (0.7427, 0.6657, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.3925, None),  # 15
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
