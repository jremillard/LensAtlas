"""US12613397B2/example-10: camera lens, 13 elements, 56.66 mm, f/1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 56.66 / 1.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-77.4967, 1.5004, (1.51601, 64.38)),  # 1
    (43.7347, 4.0249, None),
    (51.156, 7.3936, (1.58313, 59.46)),
    (-101.472, 8.08, None),
    (50.3122, 6.5974, (1.59349, 67.33)),  # 5
    (-89.357, 1.5105, (1.58, 40)),
    (370.2398, 4.5705, None),
    (0.0, 5.8219, None),  # 8: stop
    (-57.5888, 1.5101, (1.81766, 24.12)),
    (32.5428, 5.4346, (1.99999, 19.97)),  # 10
    (494.0704, 5.9097, None),
    (-31.747, 1.0002, (1.58534, 39.47)),
    (200.2081, 0.3012, None),
    (237.0926, 6.9125, (1.6935, 53.2)),
    (-36.7779, 1.5001, None),  # 15
    (65.2398, 1.2503, (1.738, 32.33)),
    (39.75, 14.4583, (1.497, 81.54)),
    (-35.8321, 1.5, None),
    (57.3259, 7.9703, (1.99999, 23.16)),
    (-124.2765, 1.5201, (1.74052, 27.97)),  # 20
    (30.4689, 13.3417, None),
    (-58.1711, 1.0004, (1.94595, 17.98)),
    (-120.6664, 18.0497, None),
    (0.0, 3.2, (1.5168, 64.2)),
    (0.0, 1.1088, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (0.0, 6.8305746e-07, 1.0516822e-10, 2.0790626e-12, 4.1583041e-16, -3.6052648e-17, 2.6729597e-20, 6.8111301e-23, 6.0317281e-25, -1.7004826e-27),
    4: (0.0, -5.927819e-07, -2.0245855e-10, 3.9735051e-12, -8.2659522e-15, -2.9365973e-17, 7.2956233e-20, -4.0957051e-23, 6.8351219e-25, -1.7608335e-27),
    14: (0.0, -6.6890946e-06, 6.8330568e-09, 5.6627438e-11, -2.1539694e-13, 9.2126224e-16, -2.4432692e-19, -3.5146956e-21, 6.500392e-24, -2.7289068e-27),
    15: (0.0, 2.9449477e-06, 2.0859421e-09, 4.7946998e-11, -7.1653446e-14, 9.4448778e-17, 1.7848308e-18, -4.0489303e-21, 2.3788955e-24, 4.4713888e-27),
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
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[22:-1])
)
print(json.dumps(out))
