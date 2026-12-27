"""US11428906B2/embodiment-5: miniature camera lens, 7 elements, 6.947 mm, f/1.89. RayOptics
0.9.12.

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
EPD = 6.947 / 1.89
HALF_FIELD = 40.16

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.38, None),  # 1: stop
    (2.677, 0.922, (1.5346, 55.69)),
    (4.06, 0.249, None),
    (4.896, 0.582, (1.5444, 55.82)),
    (19.442, 0.213, None),  # 5
    (-19.434, 0.24, (1.67, 19.39)),
    (16.168, 0.232, None),
    (17.339, 0.623, (1.5444, 55.82)),
    (-16.696, 0.101, None),
    (13.216, 0.4, (1.5444, 55.82)),  # 10
    (10.232, 0.785, None),
    (8.777, 1.047, (1.6153, 25.94)),
    (57.143, 1.169, None),
    (-8.736, 0.612, (1.5444, 55.82)),
    (4.563, 0.278, None),  # 15
    (0.0, 0.21, (1.5163, 64.14)),
    (0.0, 0.437, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.23462, 3.5431e-03, -7.7871e-04, 1.4522e-03, -1.1533e-04, -6.5367e-04, 5.4525e-04, -1.968e-04, 3.4819e-05, -2.4745e-06),
    3: (-0.27622, 1.0202e-02, -3.6547e-03, 1.4357e-02, -2.0838e-02, 2.05e-02, -1.2648e-02, 4.7881e-03, -1.0061e-03, 8.9991e-05),
    4: (4.1928, -2.9376e-03, -9.8242e-04, 7.1775e-04, -1.6042e-03, 2.207e-03, -1.6693e-03, 7.0568e-04, -1.5122e-04, 1.2372e-05),
    5: (0.0, -1.5946e-02, -9.1073e-03, 1.9282e-02, -2.448e-02, 1.961e-02, -1.0163e-02, 3.305e-03, -6.0301e-04, 4.5588e-05),
    6: (-7.4792, -2.7518e-02, 1.3487e-03, 3.1724e-02, -4.0143e-02, 2.8334e-02, -1.326e-02, 4.1595e-03, -7.8518e-04, 6.5779e-05),
    7: (-3.23, -1.3408e-02, -2.0878e-03, 2.517e-02, -2.0559e-02, 6.6661e-03, 1.3829e-04, -7.4031e-04, 2.046e-04, -1.8792e-05),
    8: (-8.6785, 9.5231e-03, -3.0441e-02, 2.2985e-02, -8.6734e-03, -2.1928e-03, 4.0912e-03, -1.9427e-03, 4.2782e-04, -3.6461e-05),
    9: (10.0, 3.4086e-02, -5.9832e-02, 5.0329e-02, -3.9664e-02, 2.421e-02, -1.0337e-02, 2.8448e-03, -4.5086e-04, 3.1238e-05),
    10: (-10.0, 3.8284e-03, -1.9256e-02, 1.5297e-02, -8.2876e-03, 3.0699e-03, -7.4329e-04, 9.9412e-05, -4.7739e-06, -1.8199e-07),
    11: (4.4205, -3.1846e-02, 1.823e-02, -8.6575e-03, 4.1841e-03, -1.4286e-03, 2.9472e-04, -3.5518e-05, 2.324e-06, -6.4167e-08),
    12: (-0.10059, -1.6033e-02, -1.2806e-03, 1.1222e-03, -7.2848e-04, 2.7937e-04, -6.1641e-05, 7.9003e-06, -5.5231e-07, 1.629e-08),
    13: (10.0, -5.1594e-03, -6.0411e-04, -3.8174e-04, 1.2495e-04, -1.8692e-05, 1.5139e-06, -3.3285e-08, -3.9193e-09, 2.1432e-10),
    14: (2.0992, -5.4705e-02, 1.3053e-02, -2.1305e-03, -7.3065e-05, 8.4418e-05, -1.2705e-05, 8.8763e-07, -3.0746e-08, 4.2781e-10),
    15: (-0.29346, -5.299e-02, 1.3544e-02, -2.7389e-03, 3.5112e-04, -2.8373e-05, 1.456e-06, -4.6407e-08, 8.4311e-10, -6.6976e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
