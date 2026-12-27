"""US9261687B2/example-3: zoom lens, 6 elements, 10 to 11.98 mm, f/2.41 to 2.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d6, d12, d14
    1: (10.0, 2.41, 23.226, 5.511, 10.948, 0.42138),
    2: (10.99, 2.53, 20.416, 5.986, 11.567, 0.405589),
    3: (11.98, 2.67, 18.025, 6.369, 12.229, 0.38917),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.0, 2.365286e-04, -6.215302e-07, 1.453875e-09, 8.570871e-13),
    2: (1.0, 2.417881e-04, -4.888696e-07, 1.692131e-10, 6.879883e-12),
}  # fmt: skip


def rows(d4, d6, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-17.988, 2.733, (1.49023, 57.45)),  # 1: stop
        (-17.988, 0.217, None),
        (864.373, 1.093, (1.60311, 60.64)),
        (12.589, d4, None),
        (16.807, 3.276, (1.72916, 54.68)),  # 5
        (-413.092, d6, None),
        (10.989, 3.417, (1.7725, 49.6)),
        (40.339, 0.652, None),
        (-29.099, 1.601, (1.80518, 25.42)),
        (8.193, 0.654, None),  # 10
        (15.33, 3.416, (1.7725, 49.6)),
        (-18.347, d12, None),
        (0.0, 0.717, (1.51633, 64.14)),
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
