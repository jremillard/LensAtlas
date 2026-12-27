"""US9671594B2/example-4: camera lens, 9 elements, 36.074 mm, f/2.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 36.074 / 2.09

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (50.0, 2.62, (1.883, 40.76)),  # 1
    (226.26139, 0.125, None),
    (27.00151, 4.031, (1.755, 52.32)),
    (-963.15334, 1.0, (1.89286, 20.36)),
    (83.83148, 2.987, None),  # 5
    (0.0, 0.825, (1.72916, 54.68)),
    (20.90289, 7.745, None),
    (0.0, 4.369, None),  # 8: stop
    (132.64135, 3.125, (1.61881, 63.85)),
    (-22.55749, 0.2, None),  # 10
    (-20.33667, 4.51, (1.7725, 49.6)),
    (-10.34, 1.06, (1.60342, 38.03)),
    (20.8906, 7.75, (1.7725, 49.6)),
    (-20.8906, 5.52, None),
    (-15.36722, 1.325, (1.51633, 64.06)),  # 15
    (-249.99776, 8.063, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.788, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    9: (-1.04748686, -2.2760733e-19, -2.0802349e-05, -4.3298867e-06, -5.7918884e-05, 5.5640025e-05, -2.0682261e-05, 1.4025478e-06, 1.2682209e-06, -3.3648635e-07, -4.8562607e-09, 1.2382396e-08, -1.1519757e-09, -1.5418714e-10, 2.8707759e-11, -4.6391994e-14, -2.1169257e-13, 9.1275014e-15, 1.0990701e-16),
    10: (-0.54007933, 3.6454439e-17, 1.8590544e-06, 8.4841462e-05, -1.5151813e-04, 1.0379053e-04, -3.3410644e-05, 3.0330865e-06, 1.1227591e-06, -3.0739112e-07, 7.7876053e-10, 7.8282607e-09, -5.8116932e-10, -9.0666938e-11, 1.0923249e-11, 4.7095043e-13, -8.3446083e-14, -7.3334746e-16, 2.3426684e-16),
    15: (-2.6703883, 0.0, 5.7707695e-04, -6.4935563e-04, 1.4360508e-04, 1.860024e-05, -1.0995732e-05, 5.1433688e-07, 3.2208451e-07, -3.8512188e-08, -4.3737797e-09, 8.8275348e-10, 1.8834119e-11, -1.0067855e-11, 1.8028145e-13, 5.7913664e-14, -2.2936538e-15, -1.3392053e-16, 7.1330757e-18),
    16: (9.635854, -7.1424225e-18, 6.8477709e-04, -7.1084551e-04, 2.0464387e-04, -9.896307e-06, -6.2909189e-06, 1.0715947e-06, 4.1489575e-08, -2.2483287e-08, 7.638923e-10, 2.1971177e-10, -1.5875357e-11, -1.0219485e-12, 1.1535417e-13, 1.4043568e-15, -3.5244204e-16, 2.6137472e-18, 2.9521639e-19),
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
print(json.dumps(out))
