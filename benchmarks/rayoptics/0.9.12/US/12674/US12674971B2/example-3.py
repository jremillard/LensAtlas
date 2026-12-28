"""US12674971B2/example-3: zoom lens, 6 elements, 0.48 to 0.47 mm, f/3.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, object distance, d4, d6, d15
    1: (0.48, 3.68, 10.0, 0.53, 1.15, 0.007409),
    2: (0.47, 3.68, 2.65, 0.73, 0.95, 0.008098),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.672, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -3.30168e-01, 1.3694e-01, -7.41702e-01, -1.96539e+00),
    6: (0.0, -1.40109e-01, 3.80112e-02, -2.40209e-01, 0.0),
}  # fmt: skip


def rows(d4, d6, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.2, (1.883, 40.76)),  # 1
        (0.6, 0.4, None),
        (0.0, 0.3, (1.494, 75.01)),
        (0.0, d4, None),
        (-1.506, 0.45, (1.8061, 40.92)),  # 5
        (-1.511, d6, None),
        (0.0, 0.0, None),  # 7: stop
        (3.179, 0.6, (1.816, 46.62)),
        (-4.176, 0.56, None),
        (1.729, 1.0, (1.57135, 52.95)),  # 10
        (-0.995, 0.3, (1.92286, 18.9)),
        (0.0, 0.65, None),
        (1.146, 0.7, (1.51633, 64.14)),
        (0.0, 0.35, (1.5051, 63.26)),
        (0.0, d15, None),  # 15
    ]


def build(table, epd, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, distance=distance)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
