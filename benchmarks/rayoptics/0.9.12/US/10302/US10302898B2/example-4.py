"""Camera lens, 13 elements, 35.122 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    20: (0.0, 1.07032e-06, 2.10443e-09, -7.08199e-12, 8.42071e-14, 0.0),
    21: (0.0, 6.44678e-06, 1.06067e-08, -4.43496e-11, 1.5912e-13, 0.0),
    24: (0.0, -5.84651e-06, 2.02183e-08, -7.43287e-11, 1.91357e-13, 0.0),
    25: (0.0, -3.49051e-06, 8.72883e-09, 2.49023e-11, -1.73432e-13, 5.3983e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18931.519, 3.2, 1.5168),  # 1
    (32.814, 24.43, None),
    (-28.665, 3.2, 1.8467),
    (190.595, 10.78, 1.8348),
    (-39.035, 0.3, None),  # 5
    (129.308, 7.27, 1.9229),
    (-99.038, 0.3, None),
    (48.348, 3.57, 1.8042),
    (58.221, 0.3, None),
    (44.196, 8.84, 1.5928),  # 10
    (-160.937, 2.4, 1.8052),
    (117.347, 4.89, None),
    (0.0, 2.8, None),
    (51.208, 1.6, 1.8467),
    (25.819, 12.59, None),  # 15
    (43.029, 2.17, 1.7234),
    (76.039, 6.33, None),
    (-27.288, 1.3, 1.8052),
    (-76.133, 1.0, None),
    (490.049, 7.0, 1.7308),  # 20
    (-28.327, 3.45, None),
    (-182.41, 1.6, 1.9212),
    (65.301, 0.75, None),
    (61.096, 6.42, 1.8074),
    (-80.356, 23.5, None),  # 25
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
out["bf"] = focus(lens)
print(json.dumps(out))
