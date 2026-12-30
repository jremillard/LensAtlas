"""Miniature camera lens, 7 elements, 1.09 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.054  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-50.0, 0.02951347, -0.01150135, 0.002018463, -0.0002032016, 1.139266e-05, -2.69184e-07),
    4: (-0.624728, 0.05825933, -0.01636682, -0.003673477, 0.002602661, -0.0004671832, 2.723445e-05),
    8: (-5.460625, -0.0205685, -0.2167706, 0.3952621, -1.152133, 0.0, 0.0),
    9: (1.951794, -0.1509679, 0.2884533, -0.4918149, 0.2467846, 0.0, 0.0),
    10: (-1.938834, -0.1201487, 0.436295, -0.8544863, 0.6146768, 0.0, 0.0),
    11: (93.482383, 0.02465543, 0.0821935, -0.1545382, 0.1365558, -0.05494896, 0.0),
    12: (-3.835578, 0.006593856, -0.07332548, 0.07567048, -0.02738198, 0.003327372, 0.0),
    13: (-49.920797, -0.1838192, 0.2592131, -0.2727883, 0.1677758, -0.03620044, 0.0),
    14: (-5.625431, -0.09847732, -0.07758803, 0.009545902, 0.04784047, -0.02191998, 0.00261623),
    15: (-1.663361, -0.1611846, -0.007322209, 0.04392431, -0.02326896, 0.005893865, -0.0006331018),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.987, 1.0, 1.7725),  # 1
    (2.745, 1.64, None),
    (1970.282, 0.84, 1.5441),
    (1.859, 0.99, None),
    (6.418, 1.1, 2.001),  # 5
    (-7.98, 0.88, None),
    (0.0, 0.03, None),
    (2.479, 0.76, 1.5441),
    (-1.578, 0.1, None),
    (-1.578, 0.4, 1.651),  # 10
    (10.246, 0.05, None),
    (2.719, 0.71, 1.5441),
    (-4.618, 0.21, None),
    (1.282, 0.45, 1.5441),
    (1.175, 0.59, None),  # 15
    (0.0, 0.11, 1.5168),
    (0.0, 0.35, None),  # 17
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
