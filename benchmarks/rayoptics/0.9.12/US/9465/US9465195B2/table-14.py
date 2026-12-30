"""Camera lens, 7 elements, 29.302 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    7: (0.0, -0.000870036789, 0.00328231387, -0.000327418321, 0.000300555114, -0.000233901433, 7.05966748e-05, -9.79502977e-06, 5.23258248e-07),
    8: (0.0, -0.00108100854, 0.00353783614, -0.000832352726, 0.000333987674, -8.59622839e-05, -1.16991267e-06, 3.51001918e-06, -3.70112053e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.1104, 0.81, 1.688931),  # 1
    (10.4998, 2.5, 1.882997),
    (316.3598, 0.25, None),
    (100.6698, 1.0, 1.897063),
    (24.8923, 2.0, None),  # 5
    (0.0, 3.86, None),
    (-7.3107, 1.0, 1.568645),
    (-17.6134, 0.31, None),
    (23.8054, 5.0, 1.834807),
    (-8.9116, 0.25, None),  # 10
    (-8.5132, 0.9, 1.6727),
    (26.3603, 4.7, None),
    (30.4201, 4.0, 1.882997),
    (169.6677, 2.48, None),
    (0.0, 2.8, 1.55),  # 15
    (0.0, 6.69497, None),  # 16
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
