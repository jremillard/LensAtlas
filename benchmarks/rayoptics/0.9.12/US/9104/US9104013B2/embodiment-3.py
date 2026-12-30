"""Miniature camera lens, 5 elements, 3.455 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.64201, 0.0084992, -0.0092351, -0.050193, 0.020267, -0.0047726, -0.15248, 0.1153),
    2: (129.4, -0.056253, -0.077557, 0.027533, -0.069768, 0.040778, 0.039567, -0.042979),
    3: (-1148.6, -0.051835, -0.087628, 0.11579, -0.065637, 0.075713, 0.011254, -0.036374),
    4: (-1.4598, -0.027484, 0.026883, 0.06431, -0.079842, 0.072871, -0.0056664, -0.0205),
    5: (-81.008, -0.010521, -0.0056174, 0.012263, 0.0, 0.0, 0.0, 0.0),
    6: (32.404, -0.019524, 0.00052429, -0.0017717, 0.0, 0.0, 0.0, 0.0),
    7: (1.4927, 0.031228, -0.05204, 0.056521, -0.017393, 0.00026175, -0.00035432, 0.0010389),
    8: (-3.8468, -0.12023, 0.048011, -0.014587, 0.01125, -0.00093358, 1.9753e-05, -0.00018652),
    9: (5.8046, -0.12655, 0.024097, 0.00036496, -0.00047028, 1.3786e-05, 1.445e-05, -2.5152e-06),
    10: (-5.878, -0.064569, 0.020197, -0.0053573, 0.00078795, -4.1192e-05, -3.6781e-06, 4.5121e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7927, 0.565, 1.5441),  # 1
    (-20.5906, 0.09, None),
    (12.38887, 0.36, 1.6355),
    (2.32164, 0.265, None),
    (7.94105, 0.52, 1.5441),  # 5
    (-9.92333, 0.35, None),
    (-2.27433, 0.55, 1.5441),
    (-0.76391, 0.05, None),
    (5.79388, 0.475, 1.5441),
    (0.75913, 0.5, None),  # 10
    (0.0, 0.3, 1.5441),
    (0.0, 0.52, None),  # 12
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
