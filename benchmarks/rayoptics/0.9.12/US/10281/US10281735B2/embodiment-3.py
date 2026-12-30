"""Camera lens, 11 elements, 24.55 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d21
    1: (3.69, 3.0, 38.01),
    2: (1.06, 1.45, 42.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -7.07218e-06, -1.52849e-08, 1.49643e-11, -7.71857e-14),
    20: (0.0, -1.18658e-05, -2.84003e-09, -1.17097e-11, -7.45942e-15),
}  # fmt: skip


def rows(d6, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (60.645, 2.99, 1.83481),  # 1
        (27.012, 8.0, None),
        (117.341, 3.0, 1.58313),
        (23.272, 5.95, None),
        (45.007, 5.97, 1.883),  # 5
        (-181.809, d6, None),
        (37.305, 4.8, 1.83481),
        (-220.69, 1.9, 1.497),
        (18.219, 5.66, None),
        (-50.884, 1.4, 1.65412),  # 10
        (108.422, 0.15, None),
        (27.172, 7.64, 1.497),
        (-35.855, d13, None),
        (0.0, 7.09, None),
        (-17.372, 3.73, 1.804),  # 15
        (-15.383, 2.15, 1.80518),
        (-54.381, 0.25, None),
        (77.012, 8.89, 1.5924),
        (-29.139, 0.25, None),
        (-146.547, 4.6, 1.804),  # 20
        (-37.218, d21, None),  # 21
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
print(json.dumps(out))
