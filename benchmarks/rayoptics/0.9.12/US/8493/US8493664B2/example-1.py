"""US8493664B2/example-1: camera lens, 12 elements, 54.9 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 54.9 / 2.88

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    2: (-6.0082, 6.4281e-05, -1.6254e-07, 6.1166e-10, -9.1348e-13),
    8: (0.941, -3.1736e-05, -1.3458e-07, 1.7985e-10, -4.4729e-12),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (53.6481, 1.2235, (1.834, 37.17)),  # 1
    (23.7149, 3.0444, None),
    (55.1154, 2.3, (1.6779, 55.43)),
    (154.6254, 0.0943, None),
    (50.0781, 2.7389, (1.834807, 42.71)),  # 5
    (-176.5486, 2.50446, None),
    (106.1229, 1.1868, (1.51612, 64.03)),
    (19.4713, 4.93, None),
    (-25.125, 1.7346, (1.62004, 36.3)),
    (37.9551, 5.8886, (1.883, 40.77)),  # 10
    (-30.3977, 10.38771, None),
    (0.0, 21.88818, None),  # 12: stop
    (316.1763, 2.9215, (1.49782, 82.56)),
    (-42.6285, 0.0456, None),
    (55.182, 4.3365, (1.603, 65.47)),  # 15
    (-38.7234, 1.0955, (1.84666, 23.78)),
    (-139.0482, 3.51915, None),
    (155.9225, 1.0955, (1.80518, 25.43)),
    (28.9155, 1.552, None),
    (68.4642, 1.1868, (1.801, 34.96)),  # 20
    (17.8157, 5.6603, (1.84666, 23.78)),
    (126.0536, 36.33, None),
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
