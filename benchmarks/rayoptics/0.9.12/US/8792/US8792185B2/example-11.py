"""Wide-angle lens, 5 elements, 2.74 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (20.0, -0.00016399, 2.8983e-06, 0.0, 0.0, 0.0, 0.0),
    2: (-0.44314, -0.00084978, -1.4491e-05, -2.4403e-05, 0.0, 0.0, 0.0),
    3: (-0.19539, 1.0556e-05, -0.00017607, -0.00033996, 2.4571e-05, 0.0, 0.0),
    4: (-99.0, 0.0037847, -0.0031285, 0.0010537, -0.00013357, 0.0, 0.0),
    6: (-25.021, -0.12507, 0.060296, -0.093766, 0.083089, -0.032483, -2.4127e-05),
    7: (-19.144, 0.0099685, -0.031849, 0.024139, -0.0083672, 0.0010308, 0.0),
    8: (10.577, 0.0044361, -0.0088201, 0.0027761, -0.0008474, 5.4108e-05, 0.0),
    9: (-2.2918, 0.006823, -0.015492, 0.0056772, -0.00039412, -0.0002787, 5.0865e-05),
    10: (-7.2102, -0.031197, -0.00041199, 0.0030557, -0.00088151, 7.9434e-05, 0.0),
    11: (-3.9758, -0.043385, 0.010823, -0.0015272, 9.0118e-05, 1.5168e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (158.228, 0.8, 1.544),  # 1
    (2.559, 3.875, None),
    (2.156, 0.932, 1.566),
    (-75.131, 0.666, None),
    (0.0, 0.762, None),  # 5
    (-88.042, 0.456, 1.634),
    (2.731, 0.088, None),
    (6.055, 1.701, 1.566),
    (-1.681, 0.143, None),
    (1.924, 0.4, 1.634),  # 10
    (1.195, 1.2, None),
    (0.0, 0.3, 1.516),
    (0.0, 0.801, None),  # 13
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
