"""US12782681B2/example-5: wide-angle lens, 7 elements, 2.245 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.245 / 2.5
HALF_FIELD = 55.78

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.458, 0.4, (1.53504, 55.7)),  # 1
    (2.118, 0.58, None),
    (0.0, 0.15, None),  # 3: stop
    (-3.465, 0.49, (1.53504, 55.7)),
    (-1.376, 0.05, None),  # 5
    (8.119, 0.89, (1.53504, 55.7)),
    (-2.162, 0.08, None),
    (-1.407, 0.34, (1.6707, 19.3)),
    (-2.759, 0.1, None),
    (19.587, 0.78, (1.53504, 55.7)),  # 10
    (-7.259, 0.1, None),
    (-10.932, 0.4, (1.53504, 55.7)),
    (-2.257, 0.1, None),
    (1.51, 0.5, (1.6707, 19.3)),
    (0.936, 0.63, None),  # 15
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 0.13, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-10.0, 2.47895e-01, -2.07611e-01, 1.92539e-01, -1.07413e-01, 2.80386e-02, 3.03216e-03, -2.57441e-03),
    2: (3.7758, 3.44844e-01, -4.37041e-03, -1.26955e+00, 6.22456e+00, -1.38639e+01, 1.65132e+01, -8.028e+00),
    4: (0.0, -1.23183e-01, -3.84616e-01, 1.29881e+00, -2.78564e+00, 0.0, 0.0, 0.0),
    5: (0.0, -1.05101e-01, 1.27912e-01, -8.19392e-01, 1.79775e+00, -1.83464e+00, 0.0, 0.0),
    6: (0.0, -4.5855e-02, 3.17041e-02, 9.22088e-03, -3.28449e-02, -3.76701e-03, 0.0, 0.0),
    7: (0.0, -1.35054e-01, 1.59987e-01, -9.10422e-02, 1.05087e-02, 0.0, 0.0, 0.0),
    8: (0.0, 1.63585e-01, 9.60355e-02, -8.29861e-02, 2.45568e-04, 1.31236e-02, 0.0, 0.0),
    9: (0.0, 1.00876e-01, 3.6042e-02, -3.91878e-02, 9.9113e-03, -5.81637e-04, 0.0, 0.0),
    10: (0.0, -9.01749e-02, 6.85541e-02, -1.39937e-02, 4.66725e-04, 0.0, 0.0, 0.0),
    11: (0.0, -1.92859e-01, 1.0818e-01, -1.78849e-02, 1.04349e-03, 0.0, 0.0, 0.0),
    12: (0.0, -5.90942e-02, 3.09392e-02, -8.946e-03, 1.30745e-03, 0.0, 0.0, 0.0),
    13: (0.0, 1.61211e-01, -5.92086e-02, 1.20593e-02, -9.47694e-04, 0.0, 0.0, 0.0),
    14: (-0.512936, -2.13959e-01, 5.36712e-02, -1.02618e-02, 3.48894e-04, 0.0, 0.0, 0.0),
    15: (-2.98502, -9.15929e-02, 3.21065e-02, -7.4885e-03, 1.05863e-03, -8.69042e-05, 3.07161e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = first_order(lens).bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
