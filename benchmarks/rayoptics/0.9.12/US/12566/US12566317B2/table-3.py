"""Wide-angle lens, 6 elements, 3.83 mm, f/2.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.074924, 0.040305, -0.33108, 1.6188, -4.6007, 7.9301, -7.8903, 4.0439, -0.7745),
    2: (0.0, -0.10774, 0.066961, -0.26468, 1.0665, -1.9932, 1.7929, -0.14117, -0.87588, 0.42909),
    3: (18.1199, -0.075333, -0.0090227, -0.019485, 0.17261, -0.30379, 0.33058, -0.24925, 0.13806, -0.038882),
    4: (0.0, -0.032952, -0.1809, 0.42357, -0.72774, 1.0059, -1.074, 0.75363, -0.27406, 0.017846),
    5: (-1.8602, -0.076768, -0.095599, 0.17179, -0.24169, 0.38388, -0.47777, 0.3574, -0.14072, 0.022493),
    6: (0.0, -0.099436, 0.07055, -0.20434, 0.3743, -0.40056, 0.25931, -0.099355, 0.020053, -0.0012781),
    7: (-1.5441, -0.23534, 0.36506, -0.80798, 1.4037, -1.5979, 1.1582, -0.51158, 0.12547, -0.013145),
    8: (0.0, -0.3169, 0.89919, -3.2771, 9.3333, -19.639, 30.344, -34.524, 28.983, -17.887),
    9: (0.0, -0.20469, 0.93552, -2.9804, 6.5467, -10.104, 11.07, -8.692, 4.9168, -1.9988),
    10: (-0.9962, 0.53651, -0.78323, 0.86829, -0.84857, 0.98353, -1.2031, 1.1551, -0.78431, 0.37127),
    11: (0.0, 0.58008, -1.1325, 1.4579, -1.3233, 0.86133, -0.4076, 0.14174, -0.03639, 0.0068767),
    12: (-1.0, -0.20977, 0.11642, -0.056127, 0.020523, -0.005516, 0.0010909, -0.00016016, 1.7584e-05, -1.4466e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.0026, 0.2647, 1.62),  # 1
    (9.9343, 0.1324, None),
    (7.5561, 0.656, 1.55),
    (-2.6972, 0.0332, None),
    (3.6357, 0.215, 1.67),  # 5
    (2.1061, 0.4555, None),
    (10.9773, 0.3145, 1.62),
    (3.9588, 0.3388, None),
    (-7.8156, 0.9587, 1.55),
    (-0.7804, 0.1507, None),  # 10
    (-3.0632, 0.7589, 1.54),
    (1.247, 0.6886, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.6156, None),  # 14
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
