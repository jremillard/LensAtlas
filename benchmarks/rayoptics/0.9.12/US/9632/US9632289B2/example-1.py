"""US9632289B2/example-1: camera lens, 14 elements, 51.52 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 51.52 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (794.4933, 1.26, (1.84666, 23.78)),  # 1
    (26.042, 4.85, (1.59522, 67.74)),
    (-60.5422, 0.1, None),
    (23.5562, 3.95, (1.7433, 49.33)),
    (-500.9101, 1.6, None),  # 5
    (-105.5377, 1.1, (1.73077, 40.5)),
    (19.2398, 2.56, None),
    (-46.3896, 1.01, (1.5168, 64.2)),
    (23.645, 2.32, (1.84666, 23.78)),
    (64.7859, 9.1, None),  # 10
    (67.7469, 2.95, (1.92286, 20.88)),
    (-67.7469, 2.67, None),
    (0.0, 12.68, None),  # 13: stop
    (-32.323, 1.02, (1.74077, 27.79)),
    (32.323, 4.55, (1.59522, 67.74)),  # 15
    (-27.4119, 0.11, None),
    (74.8635, 2.92, (1.618, 63.33)),
    (-74.8635, 1.52, None),
    (37.2563, 3.07, (1.72916, 54.68)),
    (-674.5448, 1.85, None),  # 20
    (-126.2001, 1.01, (1.69895, 30.13)),
    (25.3759, 2.75, None),
    (-47.2254, 1.33, (1.51742, 52.43)),
    (0.0, 1.48, None),
    (297.4201, 2.58, (1.67003, 47.23)),  # 25
    (-68.6822, 1.0, None),
    (0.0, 1.22, (1.5168, 64.2)),
    (0.0, 22.81, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A15
    4: (0.0, -1.9975218e-05, 6.2378398e-07, -6.7539764e-07, -1.4423201e-08, 7.9012377e-10, 1.3838857e-10, 2.1167277e-11, 4.3025158e-13, -1.6841831e-14, -2.1109002e-14, -2.4650413e-15, -5.8476062e-17, 2.9617348e-17),
    6: (0.0, 0.0, 4.1237569e-05, 0.0, -5.6417743e-07, 0.0, 3.6088348e-09, 0.0, -8.8306165e-12, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -1.7101547e-05, 3.8413905e-05, -6.373894e-07, -2.2519977e-07, -2.8870262e-08, -1.5872068e-09, 8.7049597e-11, 4.6685223e-11, 5.4433814e-12, -1.0209216e-13, -5.536815e-14, -1.2829288e-14, 1.29655e-15),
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
