"""Camera lens, 7 elements, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -8.82e-05, 6.19e-07, -9.18e-10, 0.0),
    6: (0.0, -3.57e-05, 7.26e-07, 1.38e-08, 0.0),
    14: (0.0, -1.99e-05, 2.4e-08, 1.55e-10, 0.0),
    15: (0.0, 3.84e-05, 3.95e-08, 2.45e-10, 1.41e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (24.861, 5.933, 1.773),  # 1
    (77.49, 0.2, None),
    (14.625, 6.243, 1.785),
    (7.813, 3.028, None),
    (77.518, 1.2, 1.81),  # 5
    (16.238, 5.044, None),
    (0.0, 1.682, None),
    (-22.427, 3.861, 1.729),
    (-20.533, 1.011, None),
    (29.664, 4.375, 1.804),  # 10
    (-20.091, 0.2, None),
    (-20.925, 1.2, 1.785),
    (27.008, 3.356, None),
    (27.836, 7.515, 1.67),
    (-16.968, 3.0, None),  # 15
    (0.0, 0.4, 1.517),
    (0.0, 3.0, None),
    (0.0, 0.5, 1.517),
    (0.0, 13.253, None),  # 19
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
