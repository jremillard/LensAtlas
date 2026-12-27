"""US9468358B2/example-2: wide-angle lens, 3 elements, 1.008 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.008 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.5547, (1.58913, 61.15)),  # 1
    (0.4409, 0.3126, None),
    (0.0, 0.0485, None),  # 3: stop
    (3.3689, 0.7749, (1.53389, 55.96)),
    (-0.6274, 0.1386, None),  # 5
    (2.9091, 0.6933, (1.53389, 55.96)),
    (0.0, 0.9306, None),
    (0.0, 0.9707, (1.51633, 64.14)),
    (0.0, -0.055542, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    2: (0.0, -4.4736116e-07, -2.0015989e-01, 6.132284e-03, 4.4300431e+00, 5.3752526e+00, -9.4564983e+01, 6.9699227e+02, -4.550035e+03, 2.0997826e+04, -6.8198382e+04, 1.5258039e+05, -2.2396164e+05, 1.9439236e+05, -7.5825435e+04),
    4: (0.0, 1.6739695e-02, -4.9510502e-01, -1.2203066e+00, -4.5344621e-01, 7.1630144e+01, -9.6440651e+02, 5.9748108e+03, 8.3511531e+03, -4.1981326e+05, 3.1084019e+06, -1.0894258e+07, 1.6103948e+07, 4.3145419e+06, -2.8525473e+07),
    5: (-0.68446242, 4.8337894e-02, -1.9834323e-01, -1.2281908e+01, 1.1820471e+02, -4.9714469e+02, 8.4096045e+02, 9.2683343e+01, -1.2880381e+03, 2.9136764e+03, -2.6156159e+04, 7.7409092e+04, -7.9652553e+04, 7.3397614e+03, 2.2463974e+04),
    6: (5.6843897, 7.0843911e-02, -8.8950319e-01, 6.1854369e-01, 1.1837837e+01, -3.4603406e+01, -1.2519098e+02, 7.8356767e+02, -1.1247861e+03, -5.9525565e+02, 2.0894369e+03, 1.6057878e+03, -6.7236365e+03, 5.6882669e+03, -1.5731282e+03),
}  # fmt: skip

ELEMENTS = {1: 1}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
# From surface 6, the last one with power, with the plates as thickness / index.
out["bf"] = first_order(lens).bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[5:-1])
)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
