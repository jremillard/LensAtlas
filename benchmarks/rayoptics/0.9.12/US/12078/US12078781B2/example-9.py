"""US12078781B2/example-9: camera lens, 9 elements, 31.55 mm, f/3.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 31.55 / 3.52

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-49.5824, 2.05, (1.88202, 37.22)),  # 1
    (15.0471, 2.86, None),
    (19.0059, 3.28, (1.76182, 26.52)),
    (-27.8262, 4.05, None),
    (0.0, 4.2, None),  # 5: stop
    (-13.4817, 1.59, (1.9515, 29.83)),
    (-15.9723, 0.5, None),
    (-36.5253, 1.0, (1.92286, 20.88)),
    (29.4758, 6.5, (1.43875, 94.66)),
    (-11.8166, 0.22, None),  # 10
    (3545.4494, 4.57, (1.72916, 54.68)),
    (-15.0394, 1.5, None),
    (40.7393, 2.9, (1.98613, 16.48)),
    (-184.1466, 0.71, (1.95375, 32.32)),
    (15.0001, 13.35, None),  # 15
    (35.741, 1.2, (1.48749, 70.24)),
    (27.3588, 21.67, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, -0.033638, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 3.9790571e-04, -1.0171476e-05, 1.8028661e-07, -1.4067896e-09, -2.281488e-11, 6.1433666e-13, -3.866235e-15),
    2: (0.0, 4.1841533e-04, -9.0162694e-06, 5.21778e-08, 3.1301232e-09, -7.3651672e-11, -4.5160923e-13, 1.9511796e-14),
    6: (0.0, 2.9642567e-04, -5.638206e-07, -1.0919051e-08, -1.8507702e-09, 1.0563231e-11, 2.8766649e-13, -1.3720703e-15),
    7: (0.0, 4.2978301e-04, 8.792835e-07, -2.8637486e-09, -1.389986e-09, 6.0352072e-12, 2.046527e-13, -3.0795803e-16),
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
