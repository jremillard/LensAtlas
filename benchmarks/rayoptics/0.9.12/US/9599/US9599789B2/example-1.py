"""Miniature camera lens, 5 elements, 0.897 mm, f/2.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.045  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.34777159, -0.093768232, 0.0086882617, -0.00063669379, -0.0030307945, 0.0014047834, 0.00011761894, -4.710861e-05, -1.1475705e-05, -2.9185795e-06, -1.4212873e-06, 9.0021277e-07, -4.5183816e-08, 3.4283322e-08, 2.8803282e-09, -4.6690012e-09, -5.8659603e-10, 2.5241431e-10),
    4: (-1.0, 0.70330361, -0.61524489, 0.34047821, 0.42486245, -0.095608106, -0.32961291, -0.075296742, 0.084009406, 0.064614154, -0.0088853164, 0.017241785, -0.0075158723, -0.0031171951, -0.0075547362, 0.0016795484, 0.00056153744, 0.0012319302, -0.00051443141),
    5: (-1.0, 0.28402519, -0.36214859, 0.33705968, 0.081354814, -0.37671674, 0.28727218, -0.097273002, 0.029479427, -0.028523492, 0.0055459384, -0.0061104054, 0.0039724733, 0.0037599971, 0.001334221, -0.0029687676, 5.6356413e-05, -0.00026971334, 0.00044254667),
    6: (-1.0, -0.035282441, 0.2203495, -0.26775249, -0.1610214, 0.49665734, -0.37493467, 0.018478825, -0.42894826, 0.42643478, 0.88392736, -1.3970182, 0.7672369, -0.3348602, 0.44711171, -0.56435481, 1.1448305, -0.091234912, -0.60334621),
    8: (-1.0, -0.11626986, 1.1900308, -8.3082043, 27.110213, -52.68852, 101.11172, -322.39884, 627.36742, 882.7117, -6810.6702, 11361.002, -4345.2542, 3896.7801, -28341.829, 15010.206, 67666.77, -99396.762, 39883.631),
    10: (-1.0, 0.045806684, -0.63459192, 2.3548128, -3.8668312, 1.7953687, 1.0116339, 1.0754118, -1.4822301, -4.75376, 6.3219571, -1.4434934, -0.019690042, -0.6036706, 0.055001026, -0.35746987, 0.6824728, -0.2428495, 0.0012240875),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.00837, 1.4, 1.801),  # 1
    (4.0025, 2.56012, None),
    (-1.11949, 1.1, 1.53331),
    (19.17052, 0.44392, None),
    (1.92127, 1.63858, 1.61399),  # 5
    (-9.05669, 0.22364, None),
    (0.0, 0.26585, None),
    (-51.21157, 0.19999, 1.61399),
    (2.5, 1.39097, 1.53391),
    (-1.04814, 1.5, None),  # 10
    (0.0, 0.8, 1.5168),
    (0.0, 0.01349, None),  # 12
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
