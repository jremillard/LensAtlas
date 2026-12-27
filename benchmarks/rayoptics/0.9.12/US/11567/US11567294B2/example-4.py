"""US11567294B2/example-4: camera lens, 8 elements, 20 mm, f/1.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 20 / 1.22

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.745, 2.7527, (1.68568, 52.59)),  # 1
    (37.2858, 0.2361, None),
    (11.8755, 4.2553, (1.87041, 40.18)),
    (-1304.2244, 0.7949, (1.71398, 27.9)),
    (7.4551, 2.135, None),  # 5
    (0.0, 0.7113, None),  # 6: stop
    (56.3301, 3.9394, (1.68919, 54.93)),
    (-7.3126, 0.7871, (1.78771, 24.87)),
    (-35.6681, 0.236, None),
    (57.3547, 4.2424, (1.82114, 36.63)),  # 10
    (-9.4357, 0.933, (1.51154, 51.83)),
    (0.0, 1.6989, None),
    (-14.8964, 0.9443, (1.67698, 30.46)),
    (0.0, 0.8238, None),
    (0.0, 4.3538, (1.48317, 69.78)),  # 15
    (0.0, 0.002954, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A19
    1: (0.0, 4.1657536087e-20, 2.15586997996e-04, -8.47979693725e-05, -2.04408098456e-06, 5.14039956005e-06, -2.37597509427e-07, -1.6341162782e-07, 1.07610154339e-08, 3.05900060748e-09, -2.02608664141e-10, -3.37186008403e-11, 1.83249612927e-12, 2.0220012836e-13, -6.51144847416e-15, -5.15139236616e-16, 0.0, 0.0),
    2: (0.0, -5.25843204612e-20, 2.60664085988e-04, -7.76129986092e-05, -9.50198118096e-06, 6.00688388363e-06, 2.1338458685e-07, -2.54328653666e-07, -8.63238297066e-10, 6.26446872475e-09, -5.26973164334e-11, -8.97765705768e-11, 9.17702068435e-13, 6.96232344792e-13, -4.67449654602e-15, -2.26560859932e-15, 0.0, 0.0),
    13: (0.0, -1.918980884e-19, -4.28401300418e-04, -6.07797516737e-04, 3.17255223514e-05, 1.26726824667e-04, -1.79474594204e-05, -1.28569974579e-05, 2.368890379e-06, 7.75560624753e-07, -1.5584664338e-07, -2.87213244836e-08, 5.55101822374e-09, 6.37865256125e-10, -1.0247276214e-10, -7.68998329318e-12, 7.76636775073e-13, 3.75198430444e-14),
    14: (0.0, 0.0, -3.45981846947e-05, -5.62968503244e-04, -1.40833825965e-04, 1.02882862955e-04, 1.94263312242e-05, -1.09032765546e-05, -1.43011331441e-06, 6.67180144445e-07, 6.44224871571e-08, -2.45798011394e-08, -1.76530659627e-09, 5.36814100835e-10, 2.68108179239e-11, -6.38723762061e-12, -1.70981652419e-13, 3.17996774082e-14),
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
