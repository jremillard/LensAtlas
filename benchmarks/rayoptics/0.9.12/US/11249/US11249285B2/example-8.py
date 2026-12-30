"""Camera lens, 5 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -0.001725, -8.384e-05, 2.381e-06, -2.2737e-06),
    7: (0.0, 0.004922, -0.0005075, 1.629e-05, -1.2376e-06),
    10: (-286.3, 0.01221, -0.0008762, -3.653e-05, 0.0),
    11: (1.0, 0.01012, -0.0003006, -4.311e-05, 2.3623e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.741, 1.2, 1.51633),  # 1
    (6.969, 9.98, None),
    (-3.873, 2.18, 1.804),
    (-4.946, 0.1, None),
    (0.0, 0.25, None),  # 5
    (5.079, 2.62, 1.59522),
    (-5.819, 0.1, None),
    (6.886, 1.2, 1.95906),
    (3.399, 0.81, None),
    (-22.676, 2.21, 1.48749),  # 10
    (-23.312, 2.82, None),
    (0.0, 0.4, 1.51633),
    (0.0, 0.12, None),  # 13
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
