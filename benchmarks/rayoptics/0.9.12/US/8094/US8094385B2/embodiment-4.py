"""US8094385B2/embodiment-4: camera lens, 8 elements, 51.55 mm, f/1.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 51.55 / 1.23

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-168.156, 2.0, (1.64769, 33.84)),  # 1
    (55.457, 11.323, None),
    (70.194, 9.854, (1.83481, 42.72)),
    (-155.942, 11.684, None),
    (54.017, 5.077, (1.8042, 46.5)),  # 5
    (123.828, 0.2, None),
    (36.017, 5.245, (1.83481, 42.72)),
    (56.786, 3.97, None),
    (90.783, 1.9, (1.6727, 32.17)),
    (24.235, 8.108, None),  # 10
    (0.0, 6.917, None),  # 11: stop
    (-26.06, 1.8, (1.74077, 27.76)),
    (37.821, 11.282, (1.8042, 46.5)),
    (-44.517, 0.2, None),
    (112.316, 6.0, (1.8061, 40.73)),  # 15
    (-60.026, 32.6, None),
    (0.0, 2.0, (1.5168, 64.2)),
    (0.0, 3.061871, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, 2.45088e-06, -6.92726e-10, 2.02333e-12, -1.22132e-15),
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
print(json.dumps(out))
