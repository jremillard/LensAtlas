"""Very wide projection lens with a prism inside, 6.8 mm, F/3, field 120 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.118836, -4.6878e-06, 6.57e-10, -1.7687e-11, 2.1981e-14),
    24: (-1.6613, -9.2184e-07, -1.5153e-08, 3.6094e-12, -6.4012e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (531.34, 11.0, 1.60311),  # 1
    (2838.87, 0.1, None),
    (149.577, 4.5, 1.7725),
    (28.59, 17.9, None),
    (29.671, 2.3, 1.7725),  # 5
    (22.91, 0.5, 1.5486),
    (14.36, 25.0, None),
    (0.0, 45.0, 1.62004),
    (0.0, 5.574, None),
    (70.03, 1.0, 1.804),  # 10
    (12.13, 0.1, None),
    (12.64, 3.5, 1.76182),
    (-235.77, 1.627, None),
    (0.0, 10.736, None),
    (117.04, 5.0, 1.497),  # 15
    (-16.625, 0.1, None),
    (-21.01, 4.35, 1.72047),
    (17.89, 7.5, 1.497),
    (-52.23, 0.1, None),
    (154.69, 7.85, 1.497),  # 20
    (-19.785, 1.7, 1.72047),
    (-36.25, 0.1, None),
    (389.78, 8.5, 1.48749),
    (-21.14, 6.6, None),
    (0.0, 37.0, 1.51633),  # 25
    (0.0, -0.09220977, None),  # 26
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
