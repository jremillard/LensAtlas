"""US8542448B2/table-33: miniature camera lens, 5 elements, 3.63 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.63 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.09, None),  # 1: stop
    (2.2898, 0.5711, (1.53339, 55.9)),
    (-7.6537, 0.1, None),
    (5.5006, 0.4, (1.63351, 23.6)),
    (1.9134, 0.3702, None),  # 5
    (4.1964, 0.5971, (1.53339, 55.9)),
    (7.0536, 0.4539, None),
    (11.942, 0.713, (1.53339, 55.9)),
    (-0.9331, 0.1, None),
    (-100.5627, 0.4, (1.53339, 55.9)),  # 10
    (0.7982, 0.6, None),
    (0.0, 0.145, (1.51633, 64.1)),
    (0.0, 0.3748, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    2: (2.0147359, -2.2798893e-02, 1.4768487e-01, -7.1772744e-01, 9.6819267e-01, 4.6878645e-01, -3.0149166e+00, 3.2361401e+00, -1.1871206e+00),
    3: (0.0, 3.6252967e-02, -4.5270318e-01, 1.1423778e+00, -1.9281776e+00, 2.6201081e+00, -2.7800577e+00, 1.7224149e+00, -4.4966791e-01),
    4: (0.0, 4.3760477e-02, -5.3118961e-01, 1.1929172e+00, -2.0697569e+00, 3.610116e+00, -4.4579922e+00, 2.8888274e+00, -7.2255891e-01),
    5: (0.2772714, 4.4895969e-02, -4.2848844e-01, 6.6412287e-01, -6.3281281e-01, 7.4847896e-01, -8.4648689e-01, 5.0028969e-01, -1.0912531e-01),
    6: (-4.1928155, -1.7819259e-02, 1.4872921e-02, -4.1443682e-01, 4.6976883e-01, 4.292097e-01, -1.2736308e+00, 9.8850186e-01, -2.6761898e-01),
    7: (-235.14629, -4.7734029e-02, 2.1868179e-01, -5.9202923e-01, 3.5327985e-01, 3.0953154e-01, -5.5565194e-01, 2.8022312e-01, -4.7558694e-02),
    8: (25.145033, -1.0042372e-01, 3.6076073e-01, -6.8867494e-01, 3.8316439e-01, 9.5449287e-02, -2.6309408e-01, 1.5656682e-01, -3.8914161e-02),
    9: (-9.0479536, -3.3501337e-01, 2.8261077e-01, -3.6380557e-02, -1.1321755e-01, -1.1205081e-02, 7.4265063e-02, -1.7125198e-02, -2.6288498e-03),
    10: (30.219121, -1.4922776e-01, -8.1362898e-02, 1.0384088e-01, -2.0176707e-02, 1.1123319e-02, -1.1406522e-02, 3.7622483e-03, -4.04671e-04),
    11: (-7.4666569, 9.6707826e-02, -3.2653742e-01, 2.6505296e-01, -4.7136718e-02, -6.4542042e-02, 4.6082328e-02, -1.2127605e-02, 1.1785153e-03),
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
