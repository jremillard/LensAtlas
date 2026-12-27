"""US9491348B2/example-11: camera lens, 10 elements, 47 mm, f/1.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 47 / 1.87

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-42.182, 2.05, (1.910822, 35.3)),  # 1
    (-29.059, 1.0, (1.59551, 39.2)),
    (43.897, 0.5, None),
    (41.748, 2.23, (1.768015, 49.2)),
    (223.214, 2.73, None),  # 5
    (0.0, 1.0, None),  # 6: stop
    (51.458, 1.0, (1.7552, 27.5)),
    (24.432, 9.2, (1.8042, 46.5)),
    (-49.853, 1.0, None),
    (54.661, 1.0, (1.487489, 70.4)),  # 10
    (20.856, 9.56, None),
    (45.758, 7.55, (1.618806, 63.9)),
    (-34.021, 0.0, None),
    (154.168, 4.51, (1.68893, 31.2)),
    (29.847, 12.61, None),  # 15
    (-24.433, 1.0, (1.56732, 42.8)),
    (-114.643, 2.04, (1.735001, 49.8)),
    (-60.366, 11.5, None),
    (0.0, 2.0, (1.516798, 64.2)),
    (0.0, 1.0, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 1.36704e-05, 9.88283e-09, -1.06398e-12, 2.74019e-14),
    10: (0.0, -1.16882e-05, -1.51685e-09, 0.0, 0.0),
    11: (0.0, -9.51295e-06, -1.97798e-08, 3.17626e-11, -1.92687e-13),
    13: (0.0, 4.5348e-06, -7.49023e-09, 5.17261e-11, -1.10212e-13),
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
