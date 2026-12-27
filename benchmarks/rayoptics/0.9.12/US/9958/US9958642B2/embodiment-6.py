"""US9958642B2/embodiment-6: miniature camera lens, 4 elements, 1.043 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 600.0
STOP = 1
EPD = 1.043 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.012, None),  # 1: stop
    (1.000446988, 0.186, (1.545, 55.96)),
    (-6.0357696, -0.1, None),
    (0.0, 0.176, None),
    (-4.337545744, 0.17, (1.642, 22.46)),  # 5
    (-28916.23724, 0.079, None),
    (-0.651972381, 0.266, (1.545, 55.96)),
    (-0.497406556, 0.02, None),
    (0.362732663, 0.177, (1.642, 22.46)),
    (0.304676592, 0.216, None),  # 10
    (0.0, 0.2, (1.517, 64.13)),
    (0.0, 0.26, None),
    (0.0, -0.005283, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-90.0, 1.310232e+01, -7.444401e+02, 3.707345e+04, -1.429154e+06, 3.81272e+07, -6.712446e+08, 7.382635e+09, -4.584926e+10, 1.2261e+11),
    3: (0.9483066, -4.764985e+00, 2.21986e+01, -1.58625e+03, 3.034595e+04, -2.946738e+05, 1.471009e+06, -3.259289e+06, 0.0, 0.0),
    5: (0.3225514, -4.212068e+00, -8.986938e+01, 3.949905e+03, -1.685039e+05, 4.146685e+06, -5.700304e+07, 4.475375e+08, -1.880301e+09, 3.268649e+09),
    6: (14.41165, 5.826507e+00, -1.770184e+02, 3.421422e+03, -5.616148e+04, 6.427338e+05, -4.735831e+06, 2.129845e+07, -5.284522e+07, 5.487006e+07),
    7: (-44.47187, -5.513197e-01, 1.756014e+02, -3.162749e+03, 2.463516e+04, -6.044917e+04, -4.318123e+05, 3.775033e+06, -1.121592e+07, 1.244712e+07),
    8: (-1.001136, 2.309595e+00, -6.82475e+01, 2.141488e+03, -3.013814e+04, 2.452718e+05, -1.228633e+06, 3.721181e+06, -6.250752e+06, 4.488617e+06),
    9: (-2.632225, -3.720217e+00, 4.865481e+01, -4.534249e+02, 2.505701e+03, -9.184997e+03, 2.420553e+04, -4.71445e+04, 6.085866e+04, -3.714651e+04),
    10: (-3.271975, -3.619313e-01, 3.087579e+00, -7.001472e+01, 4.578605e+02, -1.577881e+03, 3.198959e+03, -3.841218e+03, 2.541362e+03, -7.200315e+02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
