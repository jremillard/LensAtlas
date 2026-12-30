"""Camera lens, 5 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.53  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    3: (0.895, 0.0, 0.000106),
    4: (0.226, 0.000629, 8.85e-05),
    7: (-0.79, -0.000163, 2.62e-05),
    8: (-1.0, 0.00189, -2.22e-05),
    9: (-1.0, 0.00239, -7.58e-05),
    10: (0.591, -0.000493, -4.01e-05),
    11: (1.0, -0.000131, 8.32e-06),
    12: (-0.718, -2.17e-05, 4.45e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-161.3, 0.6, 1.53),  # 1
    (7.581, 3.596, None),
    (-5.814, 1.2, 1.61),
    (-5.043, 1.0, None),
    (0.0, 0.3, 1.52),  # 5
    (0.0, 1.5, None),
    (5.722, 2.219, 1.53),
    (-5.806, 0.774, None),
    (-9.461, 0.644, 1.61),
    (5.285, 2.25, None),  # 10
    (-28.253, 1.012, 1.53),
    (-6.229, 7.0, None),
    (0.0, 0.5, 1.52),
    (0.0, 3.907, None),  # 14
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
