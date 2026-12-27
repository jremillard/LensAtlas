"""US9933598B2/example-6: wide-angle lens, 6 elements, 3.17 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.17 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (19.1872, 1.02, (1.58913, 61.13)),  # 1
    (3.646, 1.9192, None),
    (-12.4211, 0.75, (1.53112, 55.3)),
    (12.9139, 0.88, None),
    (-25.8772, 3.5194, (1.6968, 55.53)),  # 5
    (-6.7127, 1.3555, None),
    (0.0, 2.077, None),  # 7: stop
    (5.4236, 1.2, (1.53112, 55.3)),
    (-5.5486, 0.2, None),
    (-44.6668, 2.0, (1.618, 63.33)),  # 10
    (-3.8586, 0.135, None),
    (-3.8051, 1.0249, (1.63367, 23.82)),
    (26.9411, 4.3139, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (0.6272345, -4.749095e-18, 1.2163829e-02, -1.601126e-03, 1.7905137e-03, -2.5409935e-03, 3.9567205e-04, 4.4087366e-04, -1.2685794e-04, -3.4587268e-05, 1.2942369e-05, 1.3427746e-06, -6.0124814e-07, -2.0544789e-08, 1.0697457e-08),
    4: (-5.9874885, 4.1044057e-17, 7.7210429e-03, 1.650262e-02, -9.2696127e-03, -2.3931982e-03, 2.3981602e-03, 3.8239552e-04, -4.4131973e-04, -2.8972009e-05, 4.4046522e-05, 9.2111854e-07, -2.1814439e-06, -1.1383709e-08, 4.3015792e-08),
    8: (3.0287923, 5.1143821e-18, 2.9152791e-03, -4.6872939e-03, -1.8909103e-03, 3.9429397e-03, 7.4943927e-04, -2.1974492e-03, 2.4518216e-04, 4.1199271e-04, -6.8818386e-05, -3.3546308e-05, 3.6525729e-06, 1.1024458e-06, 5.4730703e-08),
    9: (-0.65035601, 2.1161255e-18, 1.2801563e-02, -1.6295193e-02, 7.4304502e-03, 4.941424e-03, -4.1333223e-03, -6.5470413e-04, 9.6499792e-04, 4.3569995e-05, -1.1841192e-04, -1.2674655e-06, 7.3392693e-06, 6.682155e-09, -1.8064244e-07),
    12: (-0.36045773, 0.0, -4.4264842e-03, 2.7865906e-03, 3.4698512e-04, -2.1286148e-03, 5.3457711e-04, 4.1845964e-04, -1.55595e-04, -3.9683613e-05, 1.5662362e-05, 1.8699833e-06, -6.6093491e-07, -3.4278468e-08, 9.8164513e-09),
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
