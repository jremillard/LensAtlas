"""Small camera lens, 4 elements, 4.9 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (-268500.0, -0.062047, 0.0028252),
    2: (0.66594, -0.01231, -0.00053142),
    4: (7.5902, 0.046552, -0.0023834),
    5: (0.0, -0.0048378, -0.0075951),
    6: (-0.80643, 0.22939, -0.037555),
    7: (-0.8958, 0.095163, 0.0064385),
    8: (-10.5, 6.7626e-05, 0.0),
    9: (-0.0, 0.00063357, -0.00071839),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-193.36, 0.69, 1.5831),  # 1
    (-3.28, 0.05, None),
    (0.0, 0.08, None),
    (4.47, 0.64, 1.5256),
    (11.35, 0.92, None),  # 5
    (-0.78, 0.5, 1.5839),
    (-1.38, 0.05, None),
    (2.84, 2.0, 1.5256),
    (231.45, 2.09, None),  # 9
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
