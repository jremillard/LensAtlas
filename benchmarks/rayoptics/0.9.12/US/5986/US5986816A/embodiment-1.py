"""US5986816A/embodiment-1: eyepiece, 4 elements, 21.81 mm, f/3.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # the stop is 10.5 in front of it, no result depends on that
EPD = 21.81 / 3.63

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    3: (-45.9858, 7.043159e-05, -1.025554e-06, 2.338535e-09, -1.744236e-12),
    4: (-45.33062, -7.586274e-05, 1.134576e-07, -1.768406e-09, 3.166384e-12),
    5: (-339.5848, -1.030614e-05, 9.367678e-09, 4.62516e-11, -8.498515e-15),
    6: (-7.568682, -5.466875e-06, -1.858385e-08, -3.665305e-11, 2.194468e-13),
    7: (1.002814, 3.82159e-06, 4.282619e-08, -4.547165e-11, 4.919197e-14),
    8: (-7.516429, 9.578363e-06, 5.980394e-08, -1.755436e-10, -2.087746e-13),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-45.04546, 3.316455, (1.816, 46.6)),  # 1: stop
    (-22.75357, 0.25, None),
    (-133.9276, 4.01756, (1.8348, 42.7)),
    (-26.32556, 0.25, None),
    (93.36159, 9.329371, (1.8155, 44.3)),  # 5
    (-6.144569, 0.2018781, None),
    (-80.05402, 3.674136, (1.9525, 20.4)),
    (4.31012, 9.1936, None),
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
print(json.dumps(out))
