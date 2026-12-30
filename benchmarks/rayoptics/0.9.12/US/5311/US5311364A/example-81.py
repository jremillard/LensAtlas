"""Scanner reading lens, 6 elements, 43 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.003293, 1.16906e-06, -1.54676e-08, -4.61742e-10, 7.43398e-12),
    10: (-0.00791, 3.68268e-07, -9.54707e-10, -2.60274e-12, -9.36492e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.094, 7.03, 1.816),  # 1
    (112.988, 2.143, 1.84383),
    (34.773, 0.365, None),
    (13.451, 2.327, 1.847),
    (9.97, 10.171, None),  # 5
    (-8.765, 1.887, 1.83693),
    (-11.218, 0.381, None),
    (-86.648, 2.185, 1.83795),
    (132.868, 5.528, 1.81834),
    (-20.548, 27.535, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.156146, None),  # 12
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
