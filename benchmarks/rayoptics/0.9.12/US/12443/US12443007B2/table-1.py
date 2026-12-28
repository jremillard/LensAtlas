"""US12443007B2/table-1: wide-angle lens, 11 elements, 8.245 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 8.245 / 3.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (47.31611, 1.0, (1.64, 60.08)),  # 1
    (13.1579, 2.0, None),
    (29.47403, 2.0, (1.58313, 59.38)),
    (11.41031, 4.189, None),
    (33.85309, 1.0, (1.497, 81.61)),  # 5
    (9.64903, 5.29, None),
    (79.97125, 1.912, (1.68948, 31.02)),
    (-31.88721, 1.5, None),
    (-129.82787, 5.652, (1.53996, 59.46)),
    (15.35252, 6.006, (1.52841, 76.45)),  # 10
    (-15.86867, 0.75, None),
    (0.0, 6.858, None),  # 12: stop
    (56.42018, 1.345, (1.91082, 35.25)),
    (10.34556, 3.123, (1.7495, 35.33)),
    (43.42567, 0.1, None),  # 15
    (18.66865, 5.643, (1.4971, 81.56)),
    (-15.98781, 0.1, None),
    (32.53082, 1.0, (1.91082, 35.25)),
    (11.11491, 7.426, (1.497, 81.61)),
    (-45.34171, 9.6, None),  # 20
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 2.329, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A12
    3: (0.0, 3.1828316e-04, -1.6229715e-05, -1.1899634e-06, 6.9928956e-08, 6.5692759e-09, -3.8726298e-11, -3.2338945e-11, 1.2008502e-12, 4.1315047e-14),
    4: (0.0, 1.427926e-04, -9.3980682e-06, -1.3213442e-06, -2.9808333e-08, -1.1042903e-08, 1.1461441e-09, 2.351889e-10, -5.4981548e-12, -9.5738019e-13),
    7: (0.0, -2.5328517e-04, 0.0, 1.751774e-06, 0.0, 2.0597617e-08, 0.0, -1.8405069e-10, 0.0, 0.0),
    8: (0.0, -1.687825e-04, 0.0, 1.7114963e-06, 0.0, 4.8979619e-09, 0.0, -1.2961657e-10, 0.0, 0.0),
    16: (0.0, 5.6317909e-06, 0.0, -9.2577997e-08, 0.0, 4.3961119e-10, 0.0, -2.0075502e-11, 0.0, 0.0),
    17: (0.0, 1.0552321e-04, 0.0, -2.8300559e-07, 0.0, 2.1421643e-09, 0.0, -4.4004649e-11, 0.0, 0.0),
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
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
print(json.dumps(out))
