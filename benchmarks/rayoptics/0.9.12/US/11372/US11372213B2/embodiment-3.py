"""US11372213B2/embodiment-3: miniature camera lens, 5 elements, 3.165 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.165 / 2.2
HALF_FIELD = 37.9995

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.187, None),  # 1: stop
    (1.399, 0.437, (1.5439, 55.95)),
    (4.834, 0.036, None),
    (3.445, 0.259, (1.651, 21.49)),
    (2.174, 0.337, None),  # 5
    (4.856, 0.315, (1.651, 21.49)),
    (2.383, 0.082, None),
    (-31.768, 0.817, (1.5439, 55.95)),
    (-0.861, 0.222, None),
    (11.13, 0.409, (1.5352, 56.12)),  # 10
    (0.928, 0.43, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.546, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.507727, 5.45652e-03, 3.5263e-02, -7.76817e-01, 2.85039e+00, -4.28926e+00, 1.51626e+00, 1.03872e+00),
    3: (-11.0982, -5.97226e-01, 1.46759e+00, 1.27433e+00, -1.31282e+01, 2.11091e+01, -8.23814e+00, -2.99547e+00),
    4: (0.796103, -6.85438e-01, 1.48726e+00, 2.31745e+00, -1.6428e+01, 2.65419e+01, -1.29794e+01, -1.19361e+00),
    5: (4.21121, -2.55798e-01, 3.3495e-02, 4.13955e+00, -1.43172e+01, 2.10998e+01, -1.19803e+01, 4.78527e-01),
    6: (16.5981, -4.93767e-01, 4.47944e-01, -1.66343e+00, 8.48659e+00, -2.0549e+01, 2.36613e+01, -1.03024e+01),
    7: (4.24802, -3.67904e-01, -1.60569e-01, 8.72859e-01, -1.14579e+00, 3.93245e-01, 3.87343e-01, -3.28617e-01),
    8: (90.0001, 1.21325e-01, -5.49881e-01, 1.09217e+00, -1.13678e+00, 6.39542e-01, -1.41302e-01, -2.32744e-02),
    9: (-4.46799, -3.26658e-01, 5.20654e-01, -7.87532e-01, 9.60386e-01, -7.18859e-01, 3.12108e-01, -5.84987e-02),
    10: (12.536, -3.27621e-01, 6.25726e-02, 1.89001e-01, -2.23153e-01, 1.01922e-01, -1.7009e-02, 2.62361e-04),
    11: (-5.59661, -2.29786e-01, 1.74788e-01, -9.31506e-02, 3.12323e-02, -6.3765e-03, 7.17741e-04, -3.4062e-05),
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
