"""US12158562B2/example-11: miniature camera lens, 7 elements, 6.63 mm, f/1.88. RayOptics 0.9.12.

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
EPD = 6.63 / 1.88
HALF_FIELD = 42.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.0821, 0.6692, (1.535, 55.69)),  # 1
    (5.433, 0.0941, None),
    (0.0, 0.0651, None),  # 3: stop
    (4.7102, 0.6586, (1.535, 55.69)),
    (-75.0614, 0.03, None),  # 5
    (10.2161, 0.3, (1.671, 19.24)),
    (4.5764, 0.6021, None),
    (-252.5397, 0.4652, (1.535, 55.69)),
    (-13.3362, 0.3773, None),
    (-5.5369, 0.4826, (1.661, 20.37)),  # 10
    (99.2629, 0.1928, None),
    (3.0985, 1.0674, (1.614, 25.59)),
    (11.8623, 0.6889, None),
    (4.6518, 0.7539, (1.535, 55.69)),
    (2.0898, 0.35, None),  # 15
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 1.0231, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, -1.123206e-02, 3.79333e-03, -1.206114e-02, 1.151869e-02, -7.046395e-03, 2.652371e-03, -5.911068e-04, 7.238349e-05, -3.791284e-06),
    2: (-61.61903, 2.346536e-02, -6.245115e-02, 6.486145e-02, -5.436889e-02, 3.467812e-02, -1.5044e-02, 4.096591e-03, -6.273657e-04, 4.109582e-05),
    4: (-68.36232, 6.66663e-02, -1.18666e-01, 1.44931e-01, -1.323517e-01, 8.873097e-02, -4.015255e-02, 1.142072e-02, -1.835716e-03, 1.269794e-04),
    5: (0.0, 2.896342e-02, -1.05019e-01, 1.560455e-01, -1.455351e-01, 9.079401e-02, -3.835201e-02, 1.059129e-02, -1.722239e-03, 1.244713e-04),
    6: (0.0, 2.947791e-02, -1.049349e-01, 1.721289e-01, -1.793686e-01, 1.247735e-01, -5.813403e-02, 1.747069e-02, -3.047264e-03, 2.330075e-04),
    7: (0.0, 5.761154e-03, -1.503962e-02, 2.714509e-02, -3.195471e-02, 2.660644e-02, -1.50525e-02, 5.52126e-03, -1.159338e-03, 1.043869e-04),
    8: (0.0, -1.618043e-02, -1.089095e-03, 5.901836e-03, -1.97681e-02, 2.123081e-02, -1.192299e-02, 3.730412e-03, -5.86536e-04, 3.30616e-05),
    9: (0.0, -1.534805e-02, -4.72412e-03, 2.137516e-02, -3.51796e-02, 2.725062e-02, -1.20772e-02, 3.206855e-03, -4.720611e-04, 2.925901e-05),
    10: (0.0, -2.716087e-02, 1.926968e-02, 6.560363e-03, -1.881182e-02, 1.226671e-02, -3.943989e-03, 6.938996e-04, -6.432879e-05, 2.469514e-06),
    11: (0.0, -9.502287e-02, 5.326433e-02, -2.057229e-02, 4.086123e-03, -1.91329e-05, -1.407642e-04, 2.48882e-05, -1.785742e-06, 4.758476e-08),
    12: (-3.578744, -4.879961e-02, 2.131953e-02, -9.82663e-03, 2.631642e-03, -4.284309e-04, 4.45663e-05, -3.267302e-06, 1.84664e-07, -5.864362e-09),
    13: (0.0, 1.657095e-02, -8.353146e-03, 9.891477e-04, 3.36512e-05, -2.746097e-05, 4.085833e-06, -3.094242e-07, 1.222739e-08, -1.995365e-10),
    14: (-11.65523, -7.40684e-02, 2.306606e-02, -5.948555e-03, 1.033348e-03, -1.122193e-04, 7.597855e-06, -3.134525e-07, 7.234908e-09, -7.179068e-11),
    15: (-5.900438, -3.888531e-02, 1.012534e-02, -2.082491e-03, 2.769051e-04, -2.309154e-05, 1.206518e-06, -3.84797e-08, 6.86396e-10, -5.252663e-12),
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
