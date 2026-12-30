"""Small fisheye lens, 5 elements, 0.48 mm, f/2.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.024  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-3.2769, 0.005222, -2.316e-05, -2.582e-06, 5.506e-08),
    4: (-5.2253, 0.002786, 0.001632, 0.0001544, -3.246e-05),
    6: (-0.6251, -0.0162, -0.003543, 0.001214, -9.27e-05),
    10: (-0.5508, -0.06853, 0.2573, -0.4854, 0.0),
    11: (-4.1447, 0.1545, -0.2089, 0.6974, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.024, 0.8, 1.5251),  # 1
    (9.741, 2.692, None),
    (95.87, 0.6, 1.5251),
    (2.075, 1.711, None),
    (-12.586, 0.7, 1.5251),  # 5
    (1.583, 0.315, None),
    (2.577, 3.003, 1.9068),
    (4.131, 1.5, None),
    (0.0, 0.05, None),
    (1.141, 2.047, 1.5891),  # 10
    (-1.169, 0.5, None),
    (0.0, 0.3, 1.5163),
    (0.0, 0.275, None),  # 13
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
