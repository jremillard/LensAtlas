"""Ultra wide-angle camera lens, 8 elements, 1.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.076  # no value depends on it
DISTANCE = 4750.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    3: (5.8675, -0.026749, 0.062251, -0.077864, 0.067573, -0.041146, 0.017914, -0.0056644, 0.0013116, -0.00022218, 2.7211e-05, -2.3446e-06, 1.3477e-07, -4.6393e-09, 7.2328e-11),
    4: (-0.1816, -0.14769, 0.82606, -4.3203, 15.016, -35.258, 57.29, -65.814, 54.174, -32.046, 13.498, -3.9473, 0.76114, -0.086959, 0.0044554),
    5: (1.4952, -0.01389, 0.21753, -1.3371, 5.2712, -13.693, 24.185, -29.833, 26.163, -16.406, 7.3019, -2.2521, 0.4575, -0.055034, 0.002968),
    6: (52.7511, 0.085792, -0.5163, 4.5106, -23.976, 84.988, -209.49, 368.38, -468.08, 430.48, -283.62, 130.42, -39.725, 7.1993, -0.58744),
    8: (-99.9, 0.0087268, -0.04833, 0.056934, 0.2497, -1.1762, 2.3559, -2.8079, 2.1497, -1.0694, 0.33482, -0.06001, 0.0046983, 0.0, 0.0),
    9: (0.1256, -0.021471, 0.059646, -0.11876, 0.15943, -0.13865, 0.077516, -0.026882, 0.0051372, -0.00030093, -5.8114e-05, 8.1526e-06, 0.0, 0.0, 0.0),
    10: (0.5607, -0.023598, 0.046178, -0.089381, 0.12384, -0.12021, 0.083664, -0.042371, 0.015696, -0.0042353, 0.00081998, -0.00011046, 9.7787e-06, -5.081e-07, 1.1638e-08),
    11: (-0.3928, -0.037354, -0.10424, 0.45855, -0.80838, 0.78769, -0.44831, 0.13524, -0.004145, -0.014052, 0.0062113, -0.0013995, 0.00018528, -1.3733e-05, 4.426e-07),
    12: (-1.0289, 0.031022, 0.11025, -0.024027, -0.22594, 0.30995, -0.16801, 0.016398, 0.031691, -0.021368, 0.0070936, -0.0014278, 0.00017714, -1.2539e-05, 3.8951e-07),
    13: (99.9, 0.0047382, 0.055811, 0.013894, -0.17974, 0.30399, -0.29404, 0.19105, -0.08774, 0.028919, -0.0068064, 0.0011168, -0.00012136, 7.8476e-06, -2.2855e-07),
    14: (0.2175, 0.015023, -0.21134, 0.42561, -0.54612, 0.49482, -0.32654, 0.15918, -0.057514, 0.015317, -0.0029607, 0.00040335, -3.668e-05, 1.9975e-06, -4.927e-08),
    15: (-14.6505, 0.13551, -0.50301, 0.81048, -0.87161, 0.67731, -0.39027, 0.16857, -0.054689, 0.013249, -0.0023589, 0.00029929, -2.5579e-05, 1.3181e-06, -3.0896e-08),
    16: (-1.3164, 0.071887, -0.31336, 0.44883, -0.41781, 0.27294, -0.12871, 0.044455, -0.011303, 0.0021061, -0.00028333, 2.6709e-05, -1.669e-06, 6.192e-08, -1.029e-09),
    17: (-0.2679, 0.074397, -0.1129, 0.096392, -0.077573, 0.055481, -0.03128, 0.013131, -0.0040191, 0.00088664, -0.00013887, 1.5025e-05, -1.066e-06, 4.4582e-08, -8.325e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.2555, 0.546, 1.62),  # 1
    (3.2169, 2.2736, None),
    (-14.7991, 0.3289, 1.54),
    (1.7621, 0.1378, None),
    (3.0418, 0.7499, 1.67),  # 5
    (10.4692, 0.911, None),
    (0.0, 0.1797, None),
    (-21.4929, 1.4805, 1.54),
    (-2.5245, 0.1033, None),
    (4.8585, 1.9123, 1.69),  # 10
    (-6.8589, 0.1153, None),
    (-2.0548, 0.2997, 1.67),
    (124.146, 0.0564, None),
    (3.4991, 1.1342, 1.54),
    (-17.0068, 0.073, None),  # 15
    (1.6045, 0.9848, 1.54),
    (3.0975, 0.7884, None),
    (0.0, 0.2205, 1.52),
    (0.0, 0.5145, None),  # 19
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
