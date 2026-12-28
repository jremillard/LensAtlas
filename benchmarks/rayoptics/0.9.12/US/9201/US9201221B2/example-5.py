"""US9201221B2/example-5: wide-angle lens, 20 elements, 4.36 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.36 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (88.528, 7.5, (1.491, 57.6)),  # 1: stop
    (50.84, 16.53, None),
    (-41.721, 7.0, (1.491, 57.6)),
    (-125.39, 4.16, None),
    (67.538, 4.3, (1.6779, 55.3)),  # 5
    (43.023, 6.43, None),
    (46.704, 3.6, (1.618, 63.3)),
    (34.142, 16.31, None),
    (70.359, 2.5, (1.83481, 42.7)),
    (27.063, 24.83, None),  # 10
    (-51.138, 2.0, (1.80518, 25.4)),
    (45.453, 1.47, None),
    (51.741, 9.91, (1.65412, 39.7)),
    (-68.248, 0.2, None),
    (-76.598, 5.3, (1.51823, 58.9)),  # 15
    (-38.629, 0.2, None),
    (-54.804, 2.02, (1.618, 63.3)),
    (28.359, 10.02, (1.72047, 34.7)),
    (-456.35, 42.47, None),
    (33.839, 3.5, (1.84666, 23.8)),  # 20
    (255.595, 5.66, None),
    (-37.018, 4.84, (1.83481, 42.7)),
    (14.464, 7.21, (1.72047, 34.7)),
    (-72.821, 1.12, None),
    (39.817, 5.8, (1.497, 81.5)),  # 25
    (-31.287, 0.2, None),
    (-83.983, 3.0, (1.51007, 56.2)),
    (-40.179, 0.3, None),
    (-253.965, 1.25, (1.83481, 42.7)),
    (34.348, 7.93, (1.497, 81.6)),  # 30
    (-19.112, 0.49, None),
    (-17.857, 1.3, (1.8, 29.8)),
    (28.668, 9.12, (1.497, 81.6)),
    (-25.949, 0.3, None),
    (50.49, 8.32, (1.497, 81.6)),  # 35
    (-35.349, 9.08, None),
    (0.0, 25.0, (1.5168, 64.2)),
    (0.0, 0.01, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A13
    1: (-0.9999997, 3.87355e-06, 1.43519e-06, -5.59414e-08, -6.89702e-12, 1.21977e-11, -2.17546e-14, -2.61855e-15, 3.80756e-17, -2.4333e-19, 6.41274e-22, 0.0),
    2: (-1.0000001, 2.31441e-05, -3.62564e-07, -5.61928e-08, 8.73447e-11, 2.57814e-11, -2.5675e-13, -3.41042e-16, 5.65178e-18, -1.44695e-20, 4.36469e-22, 0.0),
    3: (-1.1123, 1.24437e-04, 1.76442e-05, -5.56015e-07, 1.91369e-09, 1.77958e-10, -2.12984e-12, -2.40791e-14, 4.31372e-16, 2.43519e-18, -5.30461e-20, 1.14444e-22),
    4: (-3.79783, 1.14617e-04, 1.42065e-05, -3.78251e-07, 7.70688e-10, 3.83148e-11, 4.81448e-13, 1.56081e-14, -2.31258e-16, -1.4787e-17, 2.54343e-19, -9.58073e-22),
    27: (0.0, 0.0, -2.59353e-05, 4.75773e-06, -1.42727e-07, -4.41534e-08, 7.80095e-09, -6.03164e-10, 2.00483e-11, 0.0, 0.0, 0.0),
    28: (0.0, 0.0, -1.53194e-05, 6.57676e-06, -6.85448e-07, 1.21107e-08, 5.8653e-09, -6.91668e-10, 2.48171e-11, 0.0, 0.0, 0.0),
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
# From surface 36, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[35:-1])
)
print(json.dumps(out))
