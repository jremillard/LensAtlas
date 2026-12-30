"""Miniature camera lens, 3 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.095  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (1.7236, 0.09909, 0.05225, -0.31623, 1.03559, -1.3002, 0.68093, 0.0),
    2: (14.1687, 0.3509, -0.75112, 2.4265, -4.56561, 5.23645, -4.08605, 0.0),
    4: (10.6808, -0.22134, -2.45386, 15.53071, -21.84669, -14.48691, -0.00074, 0.0),
    5: (-0.8673, 0.2934, -0.88076, 1.44601, -1.38373, 0.01632, 0.69065, 0.0),
    6: (-8.0093, -0.59693, 0.36398, -0.05768, -0.02935, 0.05216, -0.03018, 0.00487),
    7: (-4.1062, -0.34477, 0.24809, -0.12425, 0.03489, -0.00507, 0.00134, -0.00037),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.903, 0.57, 1.56),  # 1
    (3.617, 0.254, None),
    (0.0, 0.165, None),
    (-3.437, 1.247, 1.54),
    (-0.588, 0.05, None),  # 5
    (2.07, 0.433, 1.58),
    (0.638, 0.635, None),
    (0.0, 0.4, 1.517),
    (0.0, 0.05, None),  # 9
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
