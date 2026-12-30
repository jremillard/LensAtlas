"""Miniature camera lens, 5 elements, 3.73 mm, f/2.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-15.36148, -0.1390353, 2.163594, -3.602293, -3.841098, 8.37142, 116.2818, -583.3364, 1309.271, -2039.604, 3227.52, -4825.63, 4669.589, -2222.477, 331.2668),
    2: (-57.99096, -0.08139758, 0.8664554, -9.997452, 67.8571, -303.6302, 836.5187, -1155.493, -154.1161, 2817.973, -2363.061, -3619.728, 8451.995, -6208.581, 1636.478),
    3: (-93.71729, 0.1932863, -2.220919, 4.356374, 5.573964, -27.63068, 9.529336, 69.71251, -49.69847, -136.8524, 186.2568, -45.77974, 71.71138, -165.2244, 80.07138),
    4: (-30.16038, 0.04542397, -0.5615952, 0.97209, 1.899871, -4.514009, 2.565167, -2.183608, 15.21117, -34.10177, 35.33787, -8.26476, -13.37659, 5.954027, 0.9118274),
    5: (-101.0, -0.07078459, 0.6290423, -4.438454, 13.74038, -25.96491, 29.21953, -11.12273, -7.893429, 8.511505, -40.01582, 93.29459, -53.76208, -25.41532, 23.42703),
    6: (30.33736, 0.03725196, -0.4960033, 0.2081341, -0.525255, 3.663841, -6.507464, 1.715749, 2.294562, 8.389032, -13.98227, -0.4522347, 6.321804, 2.239999, -2.913192),
    7: (-101.0, -0.1773478, 0.2472891, -2.646392, 5.120188, -0.8270335, -9.105358, 8.699961, -11.84386, 32.77908, -23.12616, -31.04834, 51.79632, -24.00159, 3.217577),
    8: (-12.323, -0.3914425, 0.09852826, -0.457767, -0.136803, 1.157392, -1.085419, 0.6789719, -0.5662428, 0.1934824, 0.1637756, -0.06626517, -0.07202904, 0.04424766, -0.006229037),
    9: (-29.57932, 0.206667, -1.732257, -0.3024395, 3.1469, -0.5028466, -1.959576, -0.2613146, 1.936979, -0.8393665, -0.2008488, 0.2084176, -0.02990048, -0.007227979, 0.00169308),
    10: (-4.30857, 0.1078056, -1.740583, 1.881894, 0.6536518, -1.64669, 0.05960906, 0.7435696, -0.2144187, -0.07704575, -0.01524092, 0.04341265, -0.009679617, -0.001654567, 0.000545238),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.2024, 0.437, 1.533914),  # 1
    (-288.5212, 0.0999, None),
    (-2.4034, 0.35, 1.633506),
    (-103.5539, 0.1214, None),
    (2.7377, 0.3998, 1.533914),  # 5
    (7.3274, 0.6843, None),
    (4.9502, 0.4999, 1.533914),
    (0.7929, 0.0999, None),
    (0.9883, 0.3998, 1.533914),
    (1.8288, 0.4, None),  # 10
    (0.0, 0.1, 1.51633),
    (0.0, 0.283648, None),  # 12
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
print(json.dumps(out))
