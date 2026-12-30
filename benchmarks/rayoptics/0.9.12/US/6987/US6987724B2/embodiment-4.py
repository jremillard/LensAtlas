"""Blue laser disc lens with a chromatic corrector, 3 elements, 1.7824 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 405.0  # nm
STOP = 1  # not given in the patent
EPD = 0.089  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-0.697423, 0.0121877, 0.00186663, 0.000411872, -0.000145635, 6.58968e-05, 2.2426e-05, 5.60839e-06, 3.078e-06, -2.33787e-06),
    5: (-27.25819, 0.359235, 0.0784442, -1.72135, 1.96996, -1.11915e-10, -9.13659e-12, -7.35287e-13, -1.75404e-14, 6.3683e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1114.8292, 1.0, 1.741876),  # 1
    (2.57236, 3.0, 1.742841),
    (-2735.69376, 10.0, None),
    (1.41052, 2.75, 1.715566),
    (-2.48758, 0.271251, None),  # 5
    (0.0, 0.1, 1.621462),
    (0.0, 9.24131e-05, None),  # 7
]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
out["f_objective"] = focal_length(build(ROWS[3:5], first=4))
out["first_lens"] = focal_length(build(ROWS[0:2], first=1))
print(json.dumps(out))
