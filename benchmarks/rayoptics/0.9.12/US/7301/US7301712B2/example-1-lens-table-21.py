"""Miniature camera lens, 3 elements, 3.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.12923, -0.026271, -0.076282, 0.0),
    3: (-2.6868, -0.15367, 0.050013, -0.045494, 0.0),
    4: (-18.33, 0.08048, -0.008995, 0.00078434, 0.0),
    5: (-4.2745, 0.027143, 0.014933, 0.00013242, 0.0),
    6: (-34.8663, 0.032814, -0.044307, 0.023091, -0.0059202),
    7: (7.2292, 0.013056, 0.0023976, -0.0012672, -8.5404e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.12, None),  # 1
    (-2.6726, 0.9687, 1.49241),
    (-0.9138, 0.1, None),
    (2.8532, 0.8, 1.58423),
    (0.9461, 0.68, None),  # 5
    (3.3561, 1.2969, 1.49241),
    (-5.5439, 0.5, None),
    (0.0, 1.0, 1.51633),
    (0.0, 0.1749, None),  # 9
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
