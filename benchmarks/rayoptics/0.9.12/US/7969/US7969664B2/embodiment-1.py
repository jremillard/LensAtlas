"""US7969664B2/embodiment-1: miniature camera lens, 4 elements, 3.68 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2  # the stop is behind it, no result depends on that
EPD = 3.68 / 2.8

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12, A14, A16
    1: (-0.338884, -0.00201351, -0.0632634, 0.107177, -0.169248, 0.0, 0.0, 0.0),
    2: (13.4421, 0.0525614, -0.123161, -0.141528, 0.176598, 0.0, 0.0, 0.0),
    3: (-1.0, 0.125177, -0.235722, -0.0133563, 0.146175, 0.0, 0.0, 0.0),
    4: (0.800042, 0.144634, -0.126894, 0.082107, 0.0, 0.0, 0.0, 0.0),
    5: (-1.30573, 0.0284179, -0.256766, -0.062617, 0.509976, 0.142992, -1.43405, 1.00769),
    6: (-1.02146, 0.130316, -0.322351, 0.262094, -0.125891, -0.00240606, 0.0511965, -0.0294147),
    7: (-1.0, -0.31933, 0.0984235, -0.0112246, 0.0150679, -0.00738414, -0.00329043, 0.00153198),
    8: (-5.0378, -0.186511, 0.0877564, -0.0338882, 0.00671457, 0.000367034, -0.000518231, 7.14831e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.73925, 0.625, (1.544, 55.9)),  # 1
    (-5.0905, 0.154, None),  # 2: stop
    (-11.9259, 0.415, (1.632, 23.4)),
    (2.80352, 0.511, None),
    (-1.92584, 0.851, (1.544, 55.9)),  # 5
    (-0.91133, 0.05, None),
    (2.48611, 0.464, (1.53, 55.8)),
    (0.94687, 0.533, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.825, None),  # 10
]


def build():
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
