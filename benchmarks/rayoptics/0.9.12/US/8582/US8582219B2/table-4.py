"""US8582219B2/table-4: miniature camera lens, 3 elements, 3.87 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.87 / 2.07

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.174, None),  # 1: stop
    (-100.0, 1.192, (1.544, 55.9)),
    (-1.53443, 0.848, None),
    (-0.67672, 0.559, (1.632, 23.4)),
    (-1.49606, 0.05, None),  # 5
    (1.57894, 1.377, (1.544, 55.9)),
    (5.2831, 0.989, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.895, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.0, -7.36783e-02, -2.32643e-02, -3.51508e-02, 3.97775e-02, -4.59866e-02, 1.1672e-02, 0.0),
    3: (-0.656172, -3.29288e-02, 4.59297e-03, -1.24066e-02, 5.67279e-03, 1.11498e-03, -3.63634e-03, 1.10122e-03),
    4: (-2.19285, 4.88389e-02, 2.52419e-02, -1.31428e-02, 3.8639e-03, -5.95534e-04, 2.60397e-05, -2.83542e-07),
    5: (-4.87703, 3.16067e-04, 3.12248e-02, -9.69527e-03, -1.30219e-03, 1.54109e-03, -2.52709e-04, 3.27559e-07),
    6: (-5.78355, 1.72432e-02, -3.19476e-03, -6.11005e-04, 2.49032e-04, -8.71114e-05, 1.94894e-05, -2.11371e-06),
    7: (2.44343, 1.58431e-02, -1.21076e-03, -9.04997e-04, -2.34949e-04, 1.5754e-04, -2.81299e-05, 1.76891e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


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
