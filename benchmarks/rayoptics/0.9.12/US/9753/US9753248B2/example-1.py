"""US9753248B2/example-1: camera lens, 5 elements, 4.72 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.72 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.5514, 1.0, (1.755, 52.3)),  # 1
    (2.9077, 2.3634, None),
    (6.9456, 3.8, (1.83481, 42.7)),
    (-6.31, -0.0001, None),
    (0.0, 1.9999, None),  # 5: stop
    (-2.4487, 0.75, (1.6336, 23.6)),
    (4.959, 0.1571, None),
    (4.194, 1.7564, (1.53156, 55.1)),
    (-6.2562, 0.2276, None),
    (3.1686, 2.0, (1.53156, 55.1)),  # 10
    (138.7569, 3.0, None),
    (0.0, 1.1, (1.5168, 64.2)),
    (0.0, 0.5551, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    6: (-0.9992579, -5.9699053e-03, 1.2285999e-02, 5.2852114e-04, -1.1817423e-03, -3.169726e-04, 8.3400684e-05, 4.9550436e-05, -3.1125574e-05, 1.5792802e-07, 7.3132492e-08, 3.3802332e-08, 1.5690506e-08, 7.5854571e-09, 4.0506593e-09, 2.6500365e-09, 2.5811335e-09, 2.2452842e-09, 1.2774701e-09),
    7: (-0.9997449, -1.8225893e-02, -1.2743416e-03, 2.1001903e-03, -2.5437616e-04, 2.8618879e-05, -1.656013e-04, 7.7232049e-05, -1.4417842e-05, -7.0210485e-09, -4.6211652e-09, -3.295512e-09, 7.1075424e-10, 1.2754357e-09, -9.8528726e-10, 1.5064491e-11, -2.8489677e-12, 5.2905083e-12, -3.823931e-12),
    8: (-4.1563617, -1.285497e-02, 4.6648189e-03, -4.7518218e-04, -2.2830706e-04, -1.0100047e-04, 1.1928912e-05, 4.691223e-05, -1.3895009e-05, 3.8336713e-09, -3.1384589e-09, -1.5562406e-09, -6.842965e-10, 2.8261117e-11, -5.5729578e-11, -8.6938235e-11, -3.3728922e-11, -1.5742408e-11, -5.3536597e-12),
    9: (0.1347605, 1.7143856e-05, 8.5589186e-07, -2.3214484e-07, -1.8786133e-07, -9.209263e-08, -3.9254609e-08, -1.5472616e-08, -5.3182724e-09, -6.8768428e-10, 4.9499798e-10, 4.1213895e-11, 7.6276887e-11, 9.7878385e-12, 8.6211386e-12, 1.377935e-12, 2.8313804e-13, 3.4962371e-13, 8.8488943e-14),
    10: (-0.9999628, -5.7459346e-04, -7.3695708e-03, 1.1629444e-03, 3.5098824e-04, -1.1651076e-04, 1.1208749e-05, 3.9103025e-09, 1.1104387e-09, 8.8476122e-11, 1.9041671e-11, 7.4608491e-11, 3.2966795e-12, 6.5223269e-13, 4.5948785e-13, 8.1697421e-14, 2.1089862e-14, 2.6327407e-14, 4.1528361e-15),
    11: (-1.0, 8.3195182e-07, -6.9247075e-07, -3.0529328e-07, -1.0906156e-07, -3.6960727e-08, -1.2137078e-08, -3.6629166e-09, 5.5599857e-10, -9.8929181e-11, 2.2710007e-11, -5.0423555e-11, 8.9045797e-14, -1.8818889e-12, -1.8651067e-12, -3.6879402e-13, -1.8685196e-14, 3.9823042e-16, -4.0839575e-15),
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
