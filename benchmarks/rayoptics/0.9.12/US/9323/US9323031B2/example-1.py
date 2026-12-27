"""US9323031B2/example-1: wide-angle lens, 7 elements, 2.15 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 2.15 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.1794, 0.75, (1.7725, 49.6)),  # 1
    (3.7645, 1.1, None),
    (42.9119, 1.0, (1.7433, 49.33)),
    (2.9207, 1.35, None),
    (12.2269, 2.91, (1.95906, 17.47)),  # 5
    (-12.2269, 0.45, None),
    (18.923, 0.75, (1.92286, 20.88)),
    (3.5033, 0.1, None),
    (4.112, 2.87, (1.7432, 49.34)),
    (-4.112, 0.1, None),  # 10
    (0.0, 0.92, None),  # 11: stop
    (9.2163, 2.38, (1.618, 63.33)),
    (-4.0051, 0.1, None),
    (-3.3924, 1.19, (1.92286, 20.88)),
    (-6.3206, 1.93, None),  # 15
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 0.33, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (0.0, 4.20813e-02, -1.06367e-01, 1.944983e-01, -1.63667e-01, 5.985773e-02, 7.12292e-04, -5.580303e-03, -2.619656e-04, 7.23841e-04, -5.553937e-05, -6.643554e-06, -1.094144e-05, 1.049122e-07, 1.106608e-06, 7.42576e-08, -9.431533e-08, 9.951901e-09, 8.259134e-11),
    4: (0.0, 3.099364e-02, 1.246234e-03, -1.25194e-01, 3.580644e-01, -3.427789e-01, 6.81117e-02, 6.961185e-02, -9.488326e-03, -2.371498e-02, 5.266366e-03, -9.713105e-04, 2.150511e-03, 5.850954e-04, -7.599919e-04, -1.337233e-04, 1.447544e-04, -7.712842e-06, -4.120546e-06),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
print(json.dumps(out))
