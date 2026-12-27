"""US11262530B2/example-1: camera lens, 4 elements, 10.35 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 10.35 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.5173, None),  # 1: stop
    (2.803, 0.8669, (1.544, 55.86)),
    (6.7578, 0.1046, None),
    (11.7546, 0.3514, (1.65, 21.54)),
    (4.5076, 0.8248, None),  # 5
    (2.8696, 0.9271, (1.535, 55.66)),
    (4.3031, 0.8436, None),
    (0.0, 0.4974, (1.65, 21.54)),
    (0.0, 0.6292, None),
    (3.9553, 0.5342, (1.535, 55.66)),  # 10
    (2.7041, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 3.6643, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -5.273323e-03, -1.072083e-03, -3.064622e-04, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -1.563722e-02, 1.214402e-03, -2.630533e-04, -3.156556e-05, 7.253542e-06, 0.0, 0.0),
    4: (0.0, -8.122403e-03, 5.626665e-03, -9.033017e-04, 0.0, 0.0, 0.0, 0.0),
    5: (-6.07, 1.085686e-03, 2.850243e-03, 1.735028e-04, -1.075789e-04, -1.87158e-05, 0.0, 0.0),
    6: (0.0, -1.75894e-02, -3.594036e-03, 2.227164e-03, -2.815564e-04, 3.279344e-04, -1.226767e-04, 1.437481e-05),
    7: (0.0, -1.287138e-02, -2.579278e-03, -1.825874e-03, 2.963604e-03, -9.58611e-04, 1.262241e-04, 0.0),
    8: (0.0, -2.753038e-02, 3.01612e-02, -1.140848e-02, -5.161968e-03, 5.528321e-03, -1.997011e-03, 2.599796e-04),
    9: (0.0, -7.559557e-02, 7.741048e-02, -4.195589e-02, 1.227744e-02, -2.369911e-03, 1.970815e-04, 1.585783e-05),
    10: (0.0, -2.161895e-01, 7.808294e-02, -1.97108e-03, -2.010638e-02, 1.084291e-02, -2.442818e-03, 2.209336e-04),
    11: (-9.0, -1.261448e-01, 6.438565e-02, -2.411793e-02, 4.702607e-03, -4.370171e-05, -1.359987e-04, 1.594514e-05),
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
