"""US10295799B2/example-13: camera lens, 4 elements, 6.43 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.43 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.3187, 3.0, (2.001, 29.13)),  # 1
    (0.0, 0.4, None),
    (-4.8536, 0.8, (1.6336, 23.61)),
    (4.1006, 0.3815, None),
    (0.0, 0.45, None),  # 5: stop
    (16.2547, 2.8, (1.53114, 55.44)),
    (-3.5571, 0.2, None),
    (9.2079, 2.0, (1.7725, 49.6)),
    (0.0, 0.2, None),
    (0.0, 1.0, (1.5168, 64.2)),  # 10
    (0.0, 4.7255, None),
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    3: (-1.0, 2.2741981e-03, 1.3529127e-03, 1.8968717e-03, -2.9727994e-04, -8.6087094e-05, -1.1924552e-05),
    4: (-1.0, 1.9896045e-02, -6.6606611e-02, 1.2421884e-01, -1.1541948e-01, 5.6800325e-02, -1.1180052e-02),
    6: (-1.0, -2.4111549e-02, 8.7255257e-02, -1.7725113e-01, 1.7200482e-01, -8.2735017e-02, 1.5572438e-02),
    7: (-1.0, -1.0681893e-02, 1.8488144e-02, -2.3338267e-02, 1.1533534e-02, -2.6925309e-03, 1.5499083e-04),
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
