"""US12216250B2/embodiment-4: wide-angle lens, 7 elements, 3.56 mm, f/1.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.56 / 1.96
HALF_FIELD = 53.46

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-466.0962, 0.3684, (1.54, 56)),  # 1
    (11.0958, 0.5353, None),
    (3.209, 0.4777, (1.55, 48.5)),
    (15.2722, 0.0568, None),
    (0.0, 0.2608, None),  # 5: stop
    (-18.2651, 0.6027, (1.54, 56)),
    (-2.6556, 0.04, None),
    (-6.3643, 0.26, (1.67, 19.2)),
    (21.7516, 0.2451, None),
    (2.7876, 0.3, (1.67, 19.2)),  # 10
    (2.5028, 0.3554, None),
    (50.1113, 1.183, (1.57, 40.6)),
    (-1.2402, 0.4903, None),
    (-8.6154, 0.5117, (1.63, 24.8)),
    (1.7089, 0.6233, None),  # 15
    (0.0, 0.21, (1.51, 64.2)),
    (0.0, 0.42, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-99.0, 9.8057e-02, -5.0332e-02, 4.696e-02, -3.6402e-02, 2.047e-02, -7.8485e-03, 1.9402e-03, -2.8865e-04, 1.9953e-05),
    2: (48.0945, 1.5125e-01, -1.1763e-01, 2.3068e-01, -3.3199e-01, 3.4403e-01, -2.443e-01, 1.1539e-01, -3.3302e-02, 4.3269e-03),
    3: (-0.3701, 3.7043e-02, -9.5728e-02, 3.8157e-01, -1.0108e+00, 1.6764e+00, -1.7693e+00, 1.1451e+00, -4.1714e-01, 6.5897e-02),
    4: (-77.3565, -7.2424e-03, -4.3541e-02, 1.7063e-01, -5.24e-01, 9.795e-01, -1.1982e+00, 9.5534e-01, -4.5637e-01, 9.9697e-02),
    6: (-0.4645, -3.875e-02, 6.5765e-03, -1.153e-01, 2.5356e-01, -2.2915e-01, -2.0822e-01, 5.9916e-01, -4.4738e-01, 1.093e-01),
    7: (-0.7444, 5.0184e-02, -8.2626e-01, 2.7932e+00, -6.0347e+00, 8.3706e+00, -7.4636e+00, 4.1148e+00, -1.2664e+00, 1.6356e-01),
    8: (-36.3891, 5.2776e-02, -7.8859e-01, 2.3676e+00, -4.751e+00, 6.2767e+00, -5.4676e+00, 3.0237e+00, -9.623e-01, 1.3479e-01),
    9: (8.5882, -2.3212e-03, -1.6857e-01, 3.8409e-01, -6.0455e-01, 6.2496e-01, -4.2541e-01, 1.8337e-01, -4.5354e-02, 4.9363e-03),
    10: (0.3589, -1.2657e-01, 6.7246e-02, -1.9028e-02, -2.7917e-02, 4.1783e-02, -2.5788e-02, 8.5287e-03, -1.4866e-03, 1.073e-04),
    11: (-0.0024, -1.4467e-01, 1.126e-01, -9.2673e-02, 5.5987e-02, -2.4259e-02, 7.5627e-03, -1.588e-03, 1.9506e-04, -1.0405e-05),
    12: (-98.6532, -6.0444e-02, 7.6669e-02, -8.4399e-02, 6.9352e-02, -3.8268e-02, 1.3231e-02, -2.7144e-03, 3.0151e-04, -1.398e-05),
    13: (-0.9892, 9.4835e-02, -5.5827e-02, 2.821e-02, -1.2929e-02, 6.0205e-03, -1.8891e-03, 3.3355e-04, -3.0172e-05, 1.09e-06),
    14: (-0.7323, 4.4485e-02, -6.762e-02, 3.2875e-02, -9.044e-03, 1.5734e-03, -1.7478e-04, 1.196e-05, -4.5815e-07, 7.5089e-09),
    15: (-1.0004, -1.0147e-01, 2.5081e-02, -5.0054e-03, 7.2074e-04, -6.9426e-05, 4.1009e-06, -1.2686e-07, 1.1399e-09, 1.8941e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
