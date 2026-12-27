"""US7054072B2/table-9: zoom lens, 6 elements, 4.75 to 12.82 mm, f/3.09 to 5.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d11
    1: (4.75, 3.09, 9.547, 5.769),
    2: (7.95, 3.89, 3.9, 8.187),
    3: (12.82, 5.11, 0.725, 11.901),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.2064, 4.1306e-03, -8.3484e-05, 2.0876e-06, 1.382e-08),
    10: (-1.0, 7.6989e-03, 1.2038e-03, 2.5461e-05, -5.5427e-05),
    11: (-1.0, 1.2474e-02, 1.9681e-03, 6.1522e-05, -4.3647e-05),
}  # fmt: skip


def rows(d4, d11):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (39.5169, 1.0, (1.80025, 40.8)),  # 1: stop
        (3.688, 1.654, None),
        (6.6959, 1.248, (1.84666, 23.79)),
        (14.498, d4, None),
        (5.0957, 1.139, (1.618, 63.33)),  # 5
        (7097.599, 0.15, None),
        (3.949, 1.17, (1.618, 63.33)),
        (-47.1643, 0.4, (2.08165, 30.29)),
        (6.0943, 0.571, None),
        (-42.0791, 0.786, (1.67407, 55)),  # 10
        (-26.7331, d11, None),
        (0.0, 0.591, (1.5, 64)),
        (0.0, 1.05, None),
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
    # From surface 11, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[10:-1])
    )
print(json.dumps(out))
