"""Wide-angle lens, 5 elements, 3.08 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.2209561, -0.1706732, 0.1955018, -0.1775228, 0.09021894, -0.02504634, 0.0, 0.0, 0.0),
    2: (0.0, 0.3874819, -0.428529, 6.015485, -43.68224, 183.0564, -454.0239, 665.1796, -531.9237, 178.7623),
    4: (0.0, 0.02428049, 0.07053779, -0.3704243, -0.1437721, 6.095231, -21.64064, 34.39207, -26.13861, 7.792458),
    5: (1.320447, 0.04195938, -0.2506408, 1.479418, -6.2259, 17.04565, -30.92575, 34.91366, -22.09247, 6.062657),
    6: (0.0, -0.0001743464, -0.3051021, 2.233236, -8.149713, 18.00497, -24.86551, 20.53522, -9.144944, 1.678877),
    7: (0.0, -7.121319e-05, -0.3867633, 2.37324, -7.286114, 13.88148, -16.61621, 12.02589, -4.790458, 0.8073419),
    8: (11.53153, 0.01518169, -0.04519102, 0.2525043, -0.6962136, 0.9056858, -0.4614765, -0.08154853, 0.1780138, -0.05327916),
    9: (-2.049064, 0.001705614, -0.1796178, 0.3937623, -0.5014027, 0.3693652, -0.1523205, 0.02888962, 4.773631e-05, -0.0005624092),
    10: (-1.0, 0.07056451, -0.2965016, 0.5485044, -0.6692067, 0.5173987, -0.2543857, 0.07537629, -0.01204337, 0.0007882988),
    11: (-1.0, 0.1258882, -0.2719224, 0.2760103, -0.1688628, 0.06451913, -0.01541806, 0.002232341, -0.0001786339, 6.050603e-06),
    12: (-1.0, -0.02109549, -0.1746034, 0.1818123, -0.08603057, 0.02405381, -0.00425084, 0.0004693894, -2.96199e-05, 8.144665e-07),
    13: (-2.242993, -0.1905362, 0.1056281, -0.04242045, 0.01211942, -0.002398848, 0.0003193623, -2.717094e-05, 1.329166e-06, -2.834407e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.5605, 0.3275, 1.544),  # 1
    (2.706, 0.4816, None),
    (0.0, -0.0395, None),
    (4.5402, 0.609, 1.544),
    (-1.8117, 0.025, None),  # 5
    (6.4191, 0.3, 1.671),
    (3.0881, 0.3567, None),
    (-6.0409, 1.54, 1.535),
    (-1.1817, 0.02, None),
    (0.0, 0.4853, 1.671),  # 10
    (0.0, 0.2488, None),
    (0.0, 0.595, 1.639),
    (1.4808, 0.6, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.3398, None),  # 15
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
