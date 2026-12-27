"""US9261687B2/example-2: zoom lens, 6 elements, 10 to 11.98 mm, f/2.4 to 2.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d12, d14
    1: (10.0, 2.4, 23.33, 10.914, 0.429632),
    2: (10.99, 2.54, 20.097, 11.602, 0.414272),
    3: (11.98, 2.68, 17.403, 12.29, 0.397425),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.0, 2.498982e-04, -6.695187e-07, 1.763736e-09, 2.084136e-12),
    2: (1.0, 2.515328e-04, -3.943301e-07, -7.688987e-10, 2.038361e-11),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-19.244, 2.729, (1.49023, 57.45)),  # 1: stop
        (-20.395, 1.464, None),
        (-72.5, 1.091, (1.62041, 60.29)),
        (19.092, d4, None),
        (25.204, 3.411, (1.71299, 53.87)),  # 5
        (-80.731, 0.273, None),
        (11.628, 3.411, (1.7725, 49.6)),
        (36.068, 2.803, None),
        (-26.332, 2.387, (1.80518, 25.42)),
        (8.293, 0.656, None),  # 10
        (16.739, 3.41, (1.7725, 49.6)),
        (-12.876, d12, None),
        (0.0, 0.716, (1.51633, 64.14)),
        (0.0, d14, None),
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
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 12, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[11:-1])
    )
print(json.dumps(out))
