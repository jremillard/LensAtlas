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
    2: (-7.8623, 0.005899, -7.473e-06, -3.025e-06, 7.785e-09),
    4: (-1.873, 0.01628, 0.002574, 0.0002187, -3.271e-05),
    6: (-0.6373, -0.01003, -0.005635, 0.0003955, -0.000395),
    10: (-0.9224, -0.1172, 0.5039, -0.8753, 0.0),
    11: (-1.9673, 0.202, -0.1685, 0.7978, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.801, 0.8, 1.5251),  # 1
    (5.393, 3.301, None),
    (43.535, 0.601, 1.5251),
    (1.414, 1.493, None),
    (-9.426, 0.698, 1.5251),  # 5
    (1.585, 0.268, None),
    (2.468, 2.5, 1.9068),
    (3.642, 0.073, None),
    (0.0, 0.05, None),
    (0.948, 1.581, 1.5891),  # 10
    (-1.179, 0.687, None),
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
