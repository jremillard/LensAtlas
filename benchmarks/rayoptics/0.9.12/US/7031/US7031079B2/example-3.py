"""Camera lens, 3 elements, 4.212 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.58856, 0.0085264, 0.0061779, -0.0018563, -0.0012302),
    2: (15.0, -0.0094292, -0.039468, 0.043553, -0.01937),
    4: (0.9571, -0.02236, -0.2389, 0.29336, 0.36819),
    5: (-0.933821, 0.059525, -0.070445, 0.015571, 0.0054156),
    6: (0.2482, -0.14933, 0.056598, -0.0076101, -2.4802e-05),
    7: (-7.0, -0.074292, 0.0064193, 0.0015186, -0.00029432),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.823, 1.195, 1.48749),  # 1
    (17.003, 0.3, None),
    (0.0, 0.575, None),
    (-1.231, 1.371, 1.53048),
    (-0.881, 0.1, None),  # 5
    (4.98, 0.749, 1.5834),
    (1.193, 0.5, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.625943, None),  # 9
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
