"""Miniature camera lens, 5 elements, 3.04 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-2.360112, -0.00886883, 0.7114689, -9.280046, 61.84733, -239.1505, 556.7191, -770.664, 584.713, -187.381),
    3: (0.0, -0.1932386, 1.034073, -7.211921, 32.18557, -92.431, 167.6546, -186.453, 116.4196, -31.55062),
    4: (0.3178645, -0.4049923, 0.6032665, -1.544835, 6.139947, -23.18404, 54.69264, -77.19705, 60.90753, -21.07985),
    5: (-3.439155, -0.4024015, 0.6594259, -0.6281904, -0.7372985, 4.179154, -9.443783, 12.1762, -8.27524, 2.277558),
    6: (-0.6438314, -0.2546218, 0.8010714, -2.872221, 5.68838, -4.21876, -4.58273, 11.18712, -7.846053, 1.93686),
    7: (0.0, -0.09240884, -0.2197909, 2.004978, -8.246968, 18.16167, -23.43956, 17.6616, -7.199037, 1.230448),
    8: (4.15, -0.2530423, 0.2988708, 1.812122, -8.195131, 15.37494, -15.9557, 9.615552, -3.16451, 0.4404827),
    9: (-1.141638, -0.2720354, 1.255732, -2.870055, 3.977982, -3.776199, 2.585908, -1.176843, 0.3041706, -0.03304377),
    10: (0.0, 0.4020827, -0.2322801, -1.036581, 2.178238, -2.052127, 1.104073, -0.3501518, 0.06121249, -0.004559457),
    11: (0.0, 0.8414581, -1.710434, 1.731843, -1.089645, 0.4445158, -0.1168013, 0.01878252, -0.00163676, 5.620585e-05),
    12: (-0.6226082, -0.3398405, -0.01930614, 0.01803382, 0.08550935, -0.07747342, 0.02945421, -0.005588575, 0.0006122598, -2.634533e-05),
    13: (-3.703984, -0.180477, 0.03990088, 0.04432104, -0.04397914, 0.01905348, -0.004785959, 0.0007163987, -5.945931e-05, 2.114185e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.105, None),  # 1
    (2.0833, 0.4373, 1.544),
    (7.2579, 0.2052, None),
    (5.0757, 0.2026, 1.661),
    (2.3903, 0.1429, None),  # 5
    (3.4797, 0.4761, 1.535),
    (-9.873, 0.4114, None),
    (-2.7874, 0.4578, 1.535),
    (-1.1789, 0.0327, None),
    (0.0, 0.3053, 1.661),  # 10
    (0.0, 0.15, None),
    (1.3638, 0.3587, 1.535),
    (0.7042, 0.5, None),
    (0.0, 0.11, 1.617),
    (0.0, 0.5124, None),  # 15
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
