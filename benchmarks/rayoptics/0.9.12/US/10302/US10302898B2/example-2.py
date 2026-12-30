"""Camera lens, 13 elements, 34.932 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0, -6.85594e-06, -2.49441e-08, 0.0, 0.0),
    22: (0.0, -1.0229e-06, -3.37115e-08, 5.56685e-11, -9.31598e-14),
    23: (0.0, -1.91502e-06, -1.26646e-08, 2.95197e-11, -3.66394e-14),
    24: (0.0, -6.33167e-07, -3.88608e-09, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (221.544, 1.6, 1.6529),  # 1
    (32.653, 21.39, None),
    (-34.104, 1.6, 1.7588),
    (53.881, 11.59, 1.7511),
    (-53.881, 0.3, None),  # 5
    (147.171, 9.18, 1.9289),
    (-78.012, 0.3, None),
    (46.737, 8.63, 1.7394),
    (-368.586, 0.74, None),
    (-171.223, 1.6, 1.6696),  # 10
    (124.596, 0.96, None),
    (121.789, 1.6, 1.7349),
    (62.688, 6.3, None),
    (0.0, 1.5, None),
    (39.716, 1.6, 1.9111),  # 15
    (29.065, 15.84, None),
    (28.855, 4.5, 1.7292),
    (63.221, 4.39, None),
    (-174.397, 1.3, 1.8026),
    (51.077, 4.77, None),  # 20
    (123.402, 6.0, 1.7308),
    (-49.612, 3.48, None),
    (160.144, 6.73, 1.8074),
    (-48.801, 0.5, None),
    (-56.892, 1.6, 1.93),  # 25
    (0.0, 23.52, None),  # 26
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
