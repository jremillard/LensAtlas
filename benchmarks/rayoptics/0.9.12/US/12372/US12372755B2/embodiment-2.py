"""Miniature camera lens, 5 elements, 1.89 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.095  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.76649, -0.15118, 2.7598, -26.274, 118.62, -279.68, 242.21, 0.0),
    3: (-97.812, -0.52312, -0.54997, 1.6335, -14.266, 42.738, -42.929, 0.0),
    4: (-99.8, -0.85069, 0.82069, -1.9075, -12.481, 88.885, -108.19, 0.0),
    5: (-38.021, 0.16772, -3.0907, 19.421, -70.73, 128.33, -88.563, 0.0),
    6: (-99.8, -0.28532, 0.53149, 101.51, 101.51, -342.42, 566.06, -363.16),
    7: (-33.049, -1.0015, 7.8493, -54.674, 196.42, -431.9, 555.7, -296.23),
    8: (-99.8, -0.4744, 3.953, -10.237, -13.929, 93.407, -136.49, 64.815),
    9: (-4.1194, -0.27328, 0.22742, 6.4478, -16.452, 16.057, -6.6481, 0.8073),
    10: (57.243, -0.73447, 0.21493, 1.6615, -2.2875, 1.1857, -0.21917, -0.0026677),
    11: (-5.3658, -0.56299, 0.8746, -1.0593, 0.87718, -0.48096, 0.15121, -0.019737),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.12, None),  # 1
    (1.058, 0.4, 1.54),
    (9.43, 0.1, None),
    (4.289, 0.18, 1.67),
    (1.732, 0.12, None),  # 5
    (2.652, 0.25, 1.54),
    (2.294, 0.1, None),
    (25.991, 0.41, 1.54),
    (-0.501, 0.04, None),
    (11.38, 0.29, 1.54),  # 10
    (0.471, 0.3, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.21, None),  # 13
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
