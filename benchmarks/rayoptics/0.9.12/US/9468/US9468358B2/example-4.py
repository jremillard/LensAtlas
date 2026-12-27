"""US9468358B2/example-4: wide-angle lens, 2 elements, 1.008 mm, f/4.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.008 / 4.04

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.5209, (1.56864, 58.62)),  # 1
    (0.3892, 0.34, None),
    (0.0, 0.0795, None),  # 3: stop
    (0.7839, 0.7653, (1.53389, 55.96)),
    (-0.7071, 0.1447, None),  # 5
    (0.0, 0.7235, (1.51633, 64.14)),
    (0.0, 0.5722, None),
    (0.0, 1.0129, (1.51633, 64.14)),
    (0.0, -0.053488, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (0.0, -2.8203709e-01, -8.1315719e-03, -3.6455468e+00, -3.1698789e+00, 1.2250494e+01, -1.2273799e+02, 2.0650617e+02, 6.3856719e+02, -2.5809855e+03, -6.6479736e+03, 5.4763754e+04, -1.1808508e+05, 8.9963878e+04),
    4: (0.0, -1.122236e+00, 3.1488933e+01, -4.9575855e+02, 4.7357288e+03, -2.2028688e+04, -1.7348543e+04, 8.2009226e+05, -4.463606e+06, 9.4871533e+06, 5.5582718e+06, -7.113317e+07, 1.3813977e+08, -9.2344015e+07),
    5: (-0.68446242, 7.5408886e-01, -1.370527e+01, 1.989168e+02, -1.3696274e+03, 4.1806024e+03, 2.228063e+03, -5.282977e+04, 1.0873088e+05, 1.978676e+05, -1.347147e+06, 2.7437701e+06, -2.6764687e+06, 1.062952e+06),
}  # fmt: skip

ELEMENTS = {1: 1}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
# From surface 5, the last one with power, with the plates as thickness / index.
out["bf"] = first_order(lens).bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[4:-1])
)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
