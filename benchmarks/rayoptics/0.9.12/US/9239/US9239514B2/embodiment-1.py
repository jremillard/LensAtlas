"""Camera lens, 4 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.52  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.196, -0.000749, 8.76e-05, -7.68e-05, 1.223e-05),
    5: (-1.0, -0.0027, -9.49e-05, 3.6e-05, -1.97e-07),
    6: (0.018, -0.00546, 0.00023, 9.25e-06, 2.33e-06),
    7: (-1.0, 0.0277, -0.00171, 5.44e-05, 5.66e-09),
    8: (-0.776, 0.0134, -6.89e-05, -5.07e-05, 2.37e-06),
    9: (-0.514, -0.00327, 0.000231, -1.16e-05, 2.65e-07),
    10: (-0.048, -0.0009, 0.000109, -4.19e-06, 1.11e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.01, 1.938, 1.53),  # 1
    (2.844, 1.626, None),
    (0.0, 0.3, 1.52),
    (0.0, 1.027, None),
    (6.894, 1.116, 1.53),  # 5
    (-7.518, 2.007, None),
    (-1.683, 1.615, 1.61),
    (-4.503, 0.08, None),
    (6.19, 2.798, 1.53),
    (-7.058, 6.0, None),  # 10
    (0.0, 0.5, 1.52),
    (0.0, 0.992, None),  # 12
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
