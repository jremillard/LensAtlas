"""US9989741B1/embodiment-9: miniature camera lens, 5 elements, 7.2 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 7.2 / 2.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.179, None),  # 1: stop
    (4.084, 1.696, (1.545, 56)),
    (-3.944, 0.101, None),
    (-3.573, 1.21, (1.614, 26)),
    (-11.555, 0.058, None),  # 5
    (-122.969, 0.4, (1.559, 40.4)),
    (7.259, 0.294, None),
    (2.063, 0.908, (1.544, 55.9)),
    (2.217, 0.528, None),
    (0.0, 1.105, None),  # 10
    (3.192, 0.5, (1.544, 55.9)),
    (2.328, 1.2, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.202, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.1902, -3.5178e-03, -7.5917e-04, -2.005e-03, 7.4469e-04, -5.8276e-06, -1.347e-04, 3.1608e-05),
    3: (3.0786, 3.5862e-03, -8.4154e-03, 3.6773e-03, 6.9485e-04, -7.7718e-04, 1.2229e-04, 9.9017e-06),
    4: (1.5187, 3.3459e-02, -1.2972e-02, 4.7318e-03, 7.6601e-04, -8.4713e-04, 7.9965e-05, 2.8059e-05),
    5: (24.573, 2.5278e-02, -1.906e-02, 2.0201e-02, -7.9915e-03, 1.4364e-03, -1.8598e-04, 3.6137e-05),
    6: (90.0, -1.6759e-02, -5.7383e-03, 1.5647e-02, -2.2206e-03, -2.4547e-03, 1.0655e-03, -1.1874e-04),
    7: (-90.0, -4.3763e-02, 1.2265e-02, -1.3718e-03, 2.4645e-04, 2.8554e-05, -8.1911e-05, 2.3511e-05),
    8: (-4.4461, -9.4649e-03, -1.986e-03, -4.9841e-03, 1.7963e-03, -3.2363e-04, 3.5161e-05, -1.1391e-05),
    9: (-1.5923, -2.0819e-03, -1.4675e-03, -3.6836e-03, 1.1837e-03, 1.8113e-04, -1.3829e-04, 1.7814e-05),
    11: (-0.88375, -6.5926e-02, 1.1918e-02, -1.168e-03, 5.306e-05, -6.4551e-06, 1.9121e-06, -1.8771e-07),
    12: (-0.79734, -7.7908e-02, 1.6962e-02, -3.4903e-03, 5.7218e-04, -7.0381e-05, 5.6409e-06, -2.2066e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 11}  # number: front surface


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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
