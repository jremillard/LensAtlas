"""US9507127B2/example-5: camera lens, 7 elements, 4.89 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.89 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (19.8808, 0.7999, (1.7725, 49.6)),  # 1
    (3.9724, 2.1179, None),
    (-133.6526, 2.7, (1.9229, 20.9)),
    (-10.1653, 0.2497, None),
    (33.3742, 3.55, (1.618, 63.3)),  # 5
    (-6.8191, 0.2, None),
    (0.0, 0.7499, None),  # 7: stop
    (-9.0334, 0.9781, (1.9229, 18.9)),
    (12.9643, 0.6, None),
    (-132.8394, 3.0, (1.8061, 40.9)),  # 10
    (-6.8855, 0.1072, None),
    (7.7158, 3.6, (1.618, 63.3)),
    (-7.7157, 0.8801, None),
    (-5.5336, 0.8999, (1.6364, 34.5)),
    (0.0, 0.7, None),  # 15
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 2.64988, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    3: (0.0, -1.1804103e-03, 2.2329945e-03, -1.9711382e-03, 4.4551577e-04, -1.9615356e-05, 5.5820916e-05, -3.1854677e-05, 4.5271047e-06, 0.0),
    10: (0.0, 8.5939603e-03, -1.5550297e-02, 1.2774164e-02, -4.2858468e-03, -2.7637656e-04, 3.2480745e-04, 1.2564231e-04, -8.8036521e-05, 1.2375992e-05),
    11: (0.0, 4.5990284e-03, -4.1208461e-03, 6.7832681e-04, 1.1147068e-03, -6.6155419e-04, 5.3336356e-05, 5.4826563e-05, -1.7612302e-05, 1.6483969e-06),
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
