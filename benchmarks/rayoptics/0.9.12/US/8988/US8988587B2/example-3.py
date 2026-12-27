"""US8988587B2/example-3: zoom lens, 9 elements, 2.24 to 9.1 mm, f/1.24 to 2.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d8, d9, d13, d17
    1: (2.24, 1.24, 29.29, 10.86, 1.48, 1.48),
    2: (3.12, 1.39, 17.15, 9.6, 1.46, 2.77),
    3: (9.1, 2.39, 3.06, 1.19, 1.67, 10.97),
}

ASPHERES = {  # surface: K, A5, A6, A7, A8, A9
    10: (-9.72367, -1.33721e-05, 0.0, -9.33531e-07, 0.0, 6.6026e-09),
    11: (-808.126, -1.25998e-05, 0.0, -6.93092e-07, 0.0, 6.74575e-09),
}  # fmt: skip


def rows(d8, d9, d13, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (26.937, 1.05, (1.883, 40.8)),  # 1
        (15.652, 2.78, None),
        (28.796, 0.95, (1.883, 40.8)),
        (10.322, 5.71, None),
        (-92.802, 0.75, (1.834, 37.2)),  # 5
        (13.8, 1.78, None),
        (17.4, 2.88, (1.95906, 17.5)),
        (65.595, d8, None),
        (0.0, d9, None),  # 9: stop
        (18.429, 2.0, (1.75501, 51.2)),  # 10
        (124.765, 0.23, None),
        (12.57, 3.54, (1.62041, 60.3)),
        (-31.579, d13, None),
        (15.719, 0.6, (1.95906, 17.5)),
        (7.079, 1.55, None),  # 15
        (20.305, 1.79, (1.53172, 48.8)),
        (-18.342, d17, None),
        (-23.997, 0.69, (1.83481, 42.7)),
        (-20.073, 1.17, None),
        (0.0, 2.24, (1.51633, 64.1)),  # 20
        (0.0, 3.66, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
print(json.dumps(out))
