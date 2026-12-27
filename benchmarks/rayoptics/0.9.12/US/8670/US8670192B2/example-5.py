"""US8670192B2/example-5: camera lens, 5 elements, 5.58 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.58 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-18.4755, 1.196, (1.58913, 61.1)),  # 1
    (3.4671, 1.7297, None),
    (5.9015, 3.486, (1.788, 47.4)),
    (-7.7213, 0.1108, None),
    (0.0, 1.7633, None),  # 5: stop
    (-4.0673, 0.7, (1.63355, 23.6)),
    (5.6271, 0.15, None),
    (4.5276, 2.433, (1.51104, 56.8)),
    (-5.9265, 0.2, None),
    (5.2795, 1.4002, (1.51104, 56.8)),  # 10
    (85.0009, 4.0, None),
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 2.1403, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (-1.0, 1.445316e-03, -5.0521608e-04, -5.2169114e-04, -1.1096814e-04, 1.2875847e-05, 1.7807387e-05, -4.4373849e-05, -1.0141562e-05),
    7: (-1.0, 4.9510916e-04, -9.1258248e-04, 1.1111402e-04, 1.6056681e-04, -1.1977188e-04, -2.2560934e-04, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, 5.4063636e-04, 3.7544397e-03, 3.1597391e-05, -4.9754543e-05, -1.670343e-05, 1.2669522e-06, -1.9229329e-05, 3.9583927e-06),
    9: (-6.247, -2.866544e-03, -1.508978e-03, -1.6419681e-04, 2.2237079e-04, -7.9565089e-06, 5.6816421e-05, 0.0, 0.0),
    10: (-1.0, -2.5309264e-03, 3.281071e-04, 5.6581513e-05, -2.2558428e-05, -1.7116414e-05, 3.759258e-06, 0.0, 0.0),
    11: (-1.0, 1.4593309e-03, 1.1815652e-04, 1.2299779e-04, -1.4591394e-05, -4.112406e-05, 1.7157576e-06, 0.0, 0.0),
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
