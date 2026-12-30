"""Camera lens, 7 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.093  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-3.814743, -0.003692, 0.000836, -0.000229, 1.7e-05),
    15: (-29.576662, -0.013405, 0.002777, -0.00039, 2.1e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.0, 0.7, 1.772),  # 1
    (3.3, 1.76, None),
    (14.96, 0.49, 1.516),
    (2.99, 1.85, None),
    (-5.17, 2.53, 1.804),  # 5
    (-8.51, 0.15, None),
    (6.03, 2.1, 1.749),
    (-19.99, 0.63, None),
    (0.0, 1.24, None),
    (4.51, 2.2, 1.612),  # 10
    (-3.0, 0.0, None),
    (-3.0, 0.5, 1.805),
    (8.77, 0.7, None),
    (4.76, 2.22, 1.618),
    (-6.23, 1.0, None),  # 15
    (0.0, 0.8, 1.516),
    (0.0, 1.07, None),  # 17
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
