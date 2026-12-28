"""US10459195B2/example-2: wide-angle lens, 6 elements, 2.4 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.4 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (19.6147, 1.5019, (1.8042, 46.5)),  # 1
    (4.2222, 1.2428, None),
    (-56.8489, 1.5, (1.53112, 55.3)),
    (3.6494, 1.8161, None),
    (11.4009, 7.7693, (1.8515, 40.78)),  # 5
    (-7.419, 1.1002, None),
    (0.0, 0.9835, None),  # 7: stop
    (6.0933, 2.4064, (1.55032, 75.5)),
    (-3.7498, 0.2644, None),
    (-3.4734, 1.5, (1.80809, 22.76)),  # 10
    (27.7368, 0.1, None),
    (11.5212, 1.6706, (1.53112, 55.3)),
    (-4.0534, 3.2415, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (-21121.444, 1.7348943e-18, 7.0605441e-03, 7.3305304e-03, -1.2363881e-03, -1.998682e-03, 3.777059e-04, 2.8464733e-04, -5.8711912e-05, -2.6024467e-05, 5.5615815e-06, 1.5327604e-06, -3.2840131e-07, -5.5975201e-08, 1.1560817e-08, 1.1526559e-09, -2.1930296e-10, -1.0210619e-11, 1.7041722e-12),
    4: (0.0120456, 1.4385317e-17, 2.8056728e-02, -2.6973577e-02, 2.1484138e-02, 3.3014022e-03, -1.0522105e-02, 9.7325067e-04, 2.4585663e-03, -4.1062745e-04, -3.3739098e-04, 6.188279e-05, 2.8617182e-05, -4.7663167e-06, -1.4998986e-06, 1.8763678e-07, 4.5222582e-08, -2.9971815e-09, -6.0617805e-10),
    12: (-0.36796498, -3.2630485e-18, -3.3236688e-03, -3.2404276e-03, 1.7403955e-03, 2.5517546e-04, -3.4470504e-04, -5.2273752e-06, 3.5923635e-05, -8.1450375e-07, -2.1934055e-06, 6.9097052e-08, 8.124481e-08, -2.3465217e-09, -1.7982234e-09, 3.8099155e-11, 2.1886911e-11, -2.4372287e-13, -1.1275942e-13),
    13: (-0.0395467, 2.2097799e-18, 1.1017258e-03, 3.3336154e-03, -2.760713e-03, 1.2107436e-04, 7.0538811e-04, -2.1681223e-04, -6.5151006e-05, 4.4752017e-05, -1.8409543e-06, -4.4382098e-06, 8.3041793e-07, 2.3858658e-07, -6.527614e-08, -6.6783559e-09, 2.2131891e-09, 7.6279594e-11, -2.8404157e-11),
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
