"""US11237365B2/embodiment-2: miniature camera lens, 6 elements, 3.293 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 3.293 / 2.4
HALF_FIELD = 43.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.168, None),  # 1: stop
    (1.792, 0.25, (1.5439, 55.95)),
    (2.306, 0.343, None),
    (-7.16, 0.419, (1.5439, 55.95)),
    (-1.685, 0.291, None),  # 5
    (-1.635, 0.61, (1.5439, 55.95)),
    (-1.167, 0.058, None),
    (-1.146, 0.25, (1.6713, 19.24)),
    (-7.043, 0.03, None),
    (-2.422, 0.458, (1.615, 25.92)),  # 10
    (-0.833, 0.386, None),
    (2.182, 0.313, (1.5672, 37.49)),
    (0.977, 0.421, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 1.35, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (3.9617, 6.1478e-02, 8.415e-02, -1.6751e-01, 3.3465e-01, -1.1252e-01, 7.6017e-02, -3.3813e-01, 0.0, 0.0),
    3: (0.0, 2.1704e-01, 2.9565e-01, -5.9808e-01, 1.7123e+00, -2.8658e-01, 1.1464e-03, -4.4285e-04, 0.0, 0.0),
    4: (0.0, -1.33e-01, -6.6819e-01, 1.5851e+00, -3.7432e+00, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -1.4413e-01, -3.4313e-01, 6.1804e-01, -1.5605e+00, 9.0984e-01, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -1.8322e-03, 8.4122e-02, -3.0772e-01, -7.8475e-02, 8.1947e-01, -4.7781e-01, 0.0, 0.0, 0.0),
    7: (-0.096038, -3.7352e-01, 9.8711e-01, -8.9302e-01, 3.3877e-01, -2.3904e-01, 1.5132e-01, 0.0, 0.0, 0.0),
    8: (-0.18652, -1.0442e+00, 2.4868e+00, -2.2948e+00, 1.0593e+00, -3.1526e-01, 9.2635e-02, 0.0, 0.0, 0.0),
    9: (0.0, 6.9106e-02, -2.2388e+00, 5.3112e+00, -5.995e+00, 3.7732e+00, -1.2972e+00, 1.9217e-01, 0.0, 0.0),
    10: (0.0, 9.1747e-01, -3.485e+00, 6.8083e+00, -7.9122e+00, 5.3362e+00, -1.5051e+00, -4.3758e-01, 4.269e-01, -8.5113e-02),
    11: (-1.6295, 2.1952e-01, 2.1533e-02, 2.5024e-01, -1.7236e+00, 2.9509e+00, -2.4382e+00, 1.075e+00, -2.4049e-01, 2.1125e-02),
    12: (0.0, 1.9092e-01, -6.2288e-01, 6.0636e-01, -3.4002e-01, 1.0973e-01, -1.5859e-02, -1.0225e-03, 6.4026e-04, -5.9367e-05),
    13: (-1.454, -1.3563e-01, -1.2e-01, 1.9853e-01, -1.3703e-01, 5.6298e-02, -1.4543e-02, 2.319e-03, -2.0925e-04, 8.2024e-06),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
