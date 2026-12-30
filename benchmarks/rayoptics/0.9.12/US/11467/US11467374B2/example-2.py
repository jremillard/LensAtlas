"""Wide-angle lens, 7 elements, 1.232 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.062  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-3.38512, -0.00856969, 0.000650484, -1.82788e-05, 2.37224e-07, 0.0, 0.0),
    4: (-1.62065, -0.0598907, 0.204501, -0.16769, 0.0680561, -0.0138447, 0.00113096),
    5: (-1.24462, -0.0203006, -0.00485181, 0.00326609, -0.00037653, -1.34352e-05, 3.038e-21),
    6: (-2.04524, -0.0144863, 0.00158581, 0.000429263, -9.99592e-05, 2.89897e-06, 3.03833e-21),
    10: (152.248, 0.0115687, -0.0180186, 0.00604657, -0.000690061, -1.53566e-05, 3.06297e-21),
    11: (-0.574019, 0.123485, -0.0814068, 0.0227592, -0.00262791, 5.60507e-05, 3.03185e-21),
    12: (-0.574019, 0.123485, -0.0814068, 0.0227592, -0.00262791, 5.60507e-05, 3.03185e-21),
    13: (-9.86338, -0.0302532, 0.0073075, -0.00101697, 7.00083e-05, -4.38237e-10, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.755, 0.8008, 1.8042),  # 1
    (6.0193, 1.953, None),
    (1.2352, 0.8048, 1.53345),
    (0.577, 2.8316, None),
    (-3.01, 1.3, 1.65521),  # 5
    (-2.4303, 0.7254, None),
    (0.0, 0.1635, None),
    (8.5595, 1.6899, 1.618),
    (-3.0016, 0.206, None),
    (-45.0858, 0.7096, 1.65521),  # 10
    (1.9966, 0.005, 1.56732),
    (1.9966, 2.753, 1.53345),
    (-2.5644, 1.3345, None),
    (0.0, 0.7, 1.5168),
    (0.0, 0.125, None),  # 15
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
