"""US9261687B2/example-1: zoom lens, 6 elements, 10 to 11.98 mm, f/2.4 to 2.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d12, d14
    1: (10.0, 2.4, 23.571, 10.917, 0.430229),
    2: (10.99, 2.54, 20.34, 11.613, 0.415334),
    3: (11.98, 2.68, 17.647, 12.31, 0.398132),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    1: (-1.0, 3.105476e-04, -1.068407e-05, -9.625388e-07, 1.768073e-07, -1.405181e-08, 5.664081e-10, -4.305602e-12),
    2: (-1.0, 3.606347e-04, -3.472355e-05, 4.084009e-06, -2.783896e-07, 3.052325e-09, 3.735244e-10, 9.564358e-12),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-17.534, 2.729, (1.491, 57.58)),  # 1: stop
        (-18.484, 1.405, None),
        (-62.191, 1.092, (1.58913, 61.14)),
        (18.471, d4, None),
        (25.493, 3.224, (1.62299, 58.16)),  # 5
        (-53.442, 0.272, None),
        (11.368, 3.411, (1.7725, 49.6)),
        (33.466, 2.971, None),
        (-26.923, 2.388, (1.80518, 25.42)),
        (8.248, 0.645, None),  # 10
        (16.358, 3.412, (1.7725, 49.6)),
        (-13.212, d12, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
