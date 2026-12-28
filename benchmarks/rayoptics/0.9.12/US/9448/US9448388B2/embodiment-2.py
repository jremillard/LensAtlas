"""US9448388B2/embodiment-2: wide-angle lens, 5 elements, 2.399 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.399 / 1.6
HALF_FIELD = 50.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.023187, None),  # 1: stop
    (2.75623, 0.336295, (1.565, 58)),
    (5.11922, 0.221815, None),
    (2.49612, 0.2, (1.65, 21.4)),
    (1.9503, 0.085252, None),  # 5
    (3.96846, 0.54386, (1.565, 58)),
    (-4.55568, 0.261501, None),
    (-1.21688, 0.630638, (1.565, 58)),
    (-0.92725, 0.05, None),
    (1.05879, 0.470366, (1.65, 21.4)),  # 10
    (0.7337, 0.6, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.530577, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-7.526236, -1.52748e-04, -2.82924e-02, 7.39354e-03, -9.40301e-02, 8.80435e-05, 3.27915e-07),
    3: (-50.0, -7.769e-02, -8.10776e-02, 3.90879e-02, -1.96861e-01, 8.50353e-02, -2.60667e-07),
    4: (-7.140386, -2.37254e-01, 8.72894e-02, -2.52597e-01, -1.95761e-02, -5.26989e-08, 2.04814e-07),
    5: (-11.297968, -9.28523e-02, -3.24025e-02, 3.14491e-02, -5.01982e-02, 1.738e-02, 1.03678e-06),
    6: (1.235934, -1.01158e-01, -9.1968e-03, 8.03189e-03, 1.24352e-01, -1.82268e-01, 6.32774e-02),
    7: (-42.199952, -5.19222e-02, -4.89301e-02, -1.14816e-02, 1.21461e-02, 1.92447e-02, -1.29619e-02),
    8: (-6.814967, -1.16523e-01, -3.42403e-04, -2.59585e-02, 1.03148e-02, 3.16319e-02, -1.42257e-02),
    9: (-1.906798, -7.13085e-02, -2.14142e-02, 2.82371e-03, 1.74342e-03, 6.99617e-04, 4.21532e-04),
    10: (-3.150943, -1.07691e-01, 3.53305e-02, -1.69048e-02, -8.97485e-04, 2.67081e-03, -7.28291e-04),
    11: (-3.120444, -5.3907e-02, 5.06056e-03, 4.13197e-04, -2.38263e-04, 8.61673e-06, 1.70416e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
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


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
