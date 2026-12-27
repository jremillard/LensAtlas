"""US8891178B2/embodiment-10: miniature camera lens, 4 elements, 6.93 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 6.93 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number) or index
    (11.4843, 1.144, (1.571, 11.14)),  # 1
    (-13.7299, 0.85, None),
    (0.0, 0.815, None),  # 3: stop
    (-0.92077, 0.35, 1.571),
    (-4.3543, 0.082, None),  # 5
    (1.29609, 2.5, 1.528),
    (-1.72597, 0.278, None),
    (-1.19023, 1.751, 1.571),
    (-2.62792, 2.0, None),
    (0.0, 0.3, 1.51),  # 10
    (0.0, 0.5, None),
    (0.0, 0.4, 1.51),
    (0.0, 2.002, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-18.4116, 1.94583e-03, -4.94882e-04, -6.53026e-05, -9.52046e-06, 0.0, 0.0),
    2: (-11.5358, 2.82324e-03, -1.6385e-03, -1.75717e-04, 3.40279e-05, 0.0, 0.0),
    4: (-5.49134, 1.52469e-02, -3.01915e-02, 2.17558e-02, -1.75123e-02, 8.80614e-03, -1.92436e-03),
    5: (-99.0, 2.50102e-02, -2.52152e-02, 3.42044e-03, 1.65285e-03, -9.21466e-04, 1.26741e-04),
    6: (-7.76685, 1.39212e-02, -7.82303e-03, 1.61177e-03, -2.93393e-04, 0.0, 0.0),
    7: (-2.10839, 2.01672e-03, 2.74231e-03, -9.33685e-04, 6.84716e-05, 0.0, 0.0),
    8: (-1.18759, 4.29527e-02, -7.22709e-03, 9.84953e-04, -4.58319e-05, 0.0, 0.0),
    9: (-1.1275, 1.01411e-02, -2.03315e-04, 1.0476e-05, -2.68873e-06, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {2: 4, 3: 6, 4: 8}  # number: front surface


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
        sm.add_surface(
            [radius, thickness, *(glass if isinstance(glass, tuple) else [glass] if glass else [])]
        )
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
