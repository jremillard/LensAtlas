"""US11262546B2/example-7: miniature camera lens, 7 elements, 4.44 mm, f/1.46. RayOptics 0.9.12.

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
EPD = 4.44 / 1.46
HALF_FIELD = 38.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.6, None),  # 1: stop
    (2.1301, 0.8508, (1.544, 55.57)),
    (12.5213, 0.03, None),
    (4.5209, 0.238, (1.661, 20.37)),
    (2.8489, 0.2783, None),  # 5
    (0.0, 0.1597, None),
    (9.3459, 0.4852, (1.544, 55.57)),
    (-22.3715, 0.1061, None),
    (-7.6502, 0.2999, (1.661, 20.37)),
    (1703.531, 0.2635, None),  # 10
    (4.737, 0.3989, (1.544, 55.57)),
    (2.0356, 0.119, None),
    (1.8904, 0.5602, (1.544, 55.57)),
    (-2.9311, 0.4741, None),
    (-3.6453, 0.4018, (1.535, 55.66)),  # 15
    (2.4047, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.3811, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.9823588, 8.463909e-03, 9.604817e-03, -2.01218e-03, -4.034004e-03, 3.446551e-03, -8.641725e-04, 0.0),
    3: (28.7191, -3.908483e-02, 4.213462e-02, -4.502549e-02, 3.03939e-02, -1.092454e-02, 1.482921e-03, 0.0),
    4: (6.023013, -6.608832e-02, 5.08968e-03, -4.225094e-03, 1.840005e-02, -1.215942e-02, 2.590313e-03, 0.0),
    5: (-12.57969, 3.673983e-02, -4.08276e-02, -1.932728e-02, 7.566452e-02, -5.330692e-02, 1.291094e-02, 0.0),
    7: (5.463302, 1.321265e-02, -6.184944e-02, 4.378083e-02, -4.0234e-02, 1.739122e-02, -3.348473e-03, 0.0),
    8: (0.0, 1.439471e-01, -3.561308e-01, 4.696489e-01, -4.331358e-01, 1.992637e-01, -3.445673e-02, 0.0),
    9: (2.731958, 1.24188e-01, -3.886623e-01, 5.213669e-01, -4.680477e-01, 2.417486e-01, -6.120298e-02, 5.741055e-03),
    10: (0.0, -1.731737e-02, -4.305601e-02, -2.491983e-02, 6.55046e-02, -3.32772e-02, 4.579027e-03, 3.368663e-04),
    11: (3.145205, -1.590424e-01, 1.523575e-01, -1.056721e-01, 3.500628e-03, 3.341165e-02, -1.598679e-02, 2.267719e-03),
    12: (-3.562397, -3.446364e-01, 2.995538e-01, -2.409359e-01, 1.226143e-01, -3.461828e-02, 5.096118e-03, -3.109615e-04),
    13: (-0.3965832, -1.573762e-01, 1.065712e-01, -8.124638e-02, 2.657729e-02, -3.816524e-03, 2.091134e-04, -1.506275e-06),
    14: (-34.81758, 1.060895e-02, 8.070143e-02, -8.004663e-02, 3.070488e-02, -5.940645e-03, 5.81537e-04, -2.299858e-05),
    15: (-48.62829, -2.031755e-01, 9.269968e-02, -1.740444e-02, 8.248714e-04, 2.359584e-04, -4.095271e-05, 1.979074e-06),
    16: (-0.3740797, -1.791326e-01, 8.651954e-02, -3.056213e-02, 6.776403e-03, -9.022233e-04, 6.544312e-05, -1.991338e-06),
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
