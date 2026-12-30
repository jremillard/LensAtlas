"""Camera lens, 5 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-2.19052, 0.0009027, -4.2e-06, -1.134e-06, -3.393e-08),
    7: (0.0, 0.001929, -8.131e-05, 1.646e-06, -7.612e-08),
    10: (0.36617, 0.002702, -0.0002153, -4.698e-07, -6.187e-08),
    11: (1.0, 0.003434, 5.346e-05, -1.551e-06, 4.036e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (29.06, 3.15, 1.51633),  # 1
    (4.567, 7.66, None),
    (-5.351, 3.0, 1.804),
    (-6.876, 1.0, None),
    (0.0, 0.1, None),  # 5
    (5.711, 2.69, 1.53775),
    (-8.517, 1.56, None),
    (17.424, 1.2, 1.80809),
    (4.315, 0.1, None),
    (4.677, 3.54, 1.48749),  # 10
    (-527.796, 3.49, None),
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
