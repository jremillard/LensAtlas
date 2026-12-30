"""Infrared lens with four plastic lenses, 4 elements, 2.13 mm, f/1.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.74145, -0.072115, 0.2227, -0.5016, 0.46216, -0.99356, 0.56477),
    4: (-110.74, -0.029276, -0.0097072, -0.87895, 1.6117, -1.226, 0.34157),
    5: (-0.71821, 0.37014, -0.073933, -0.44861, 1.5997, -1.6123, 0.56958),
    6: (-0.56275, 0.39031, -0.027197, -0.40306, 1.5759, -1.7099, 0.43946),
    7: (-0.3125, 0.22553, -0.13135, -0.128, 1.9634, -1.5821, -0.13424),
    8: (-1.4231, -0.006272, 0.27855, -0.076786, 0.51479, -0.72367, 1.0561),
    9: (-25.179, -0.041288, -0.12482, 0.35445, -0.80165, 0.6176, -0.12742),
    10: (-10.258, -0.053132, -0.05918, -0.032862, 0.051548, -0.031539, 0.0049598),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.05, None),  # 1
    (0.0, -0.05, None),
    (1.326, 0.628, 1.6153),
    (-19.307, 0.095, None),
    (-1.416, 0.324, 1.6153),  # 5
    (-1.513, 0.192, None),
    (-1.062, 0.271, 1.6153),
    (-0.965, 0.033, None),
    (1.692, 0.319, 1.6153),
    (1.22, 0.468, None),  # 10
    (0.0, 0.21, 1.51),
    (0.0, 0.45, None),  # 12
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
