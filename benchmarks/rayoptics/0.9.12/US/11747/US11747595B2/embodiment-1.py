"""US11747595B2/embodiment-1: miniature camera lens, 7 elements, 6.141 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 6.141 / 1.6
HALF_FIELD = 36.325

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.937, None),  # 1: stop
    (2.429, 1.197, (1.5444, 55.82)),
    (10.555, 0.153, None),
    (8.265, 0.315, (1.67, 19.39)),
    (4.037, 0.52, None),  # 5
    (10.658, 0.362, (1.67, 19.39)),
    (10.189, 0.219, None),
    (-40.618, 0.586, (1.5444, 55.82)),
    (-7.805, 0.584, None),
    (10.182, 0.431, (1.5765, 35.76)),  # 10
    (9.865, 0.297, None),
    (2.568, 0.576, (1.5444, 55.82)),
    (2.71, 0.586, None),
    (12.216, 0.534, (1.5346, 55.69)),
    (3.01, 0.324, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.391, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.0069009, -3.1766e-04, 1.7722e-03, -2.2796e-03, 2.0847e-03, -1.2325e-03, 4.7673e-04, -1.1743e-04, 1.6865e-05, -1.1112e-06),
    3: (-28.979, -2.0001e-02, 1.2289e-02, -2.4248e-03, -2.1219e-03, 2.18e-03, -9.873e-04, 2.5068e-04, -3.4272e-05, 1.9519e-06),
    4: (-26.451, -4.1164e-02, 2.9661e-02, -5.4684e-03, -6.2805e-03, 6.6211e-03, -3.1762e-03, 8.7461e-04, -1.3111e-04, 8.3272e-06),
    5: (-1.0915, -2.6052e-02, 2.9454e-02, -2.1329e-02, 3.1022e-02, -3.769e-02, 2.8002e-02, -1.1999e-02, 2.7457e-03, -2.5704e-04),
    6: (-2.5786, -2.5064e-02, -2.2402e-02, 4.135e-02, -4.8863e-02, 3.3322e-02, -1.279e-02, 2.1365e-03, 8.7588e-05, -5.2802e-05),
    7: (-3.6904, -2.0864e-02, -2.2906e-02, 2.8024e-02, -2.3944e-02, 1.3028e-02, -4.4031e-03, 8.8307e-04, -8.5452e-05, 1.9518e-06),
    8: (30.0, -7.373e-03, -2.1066e-02, 1.9129e-02, -1.1094e-02, 4.3689e-03, -7.989e-04, -6.298e-06, 2.1553e-05, -2.0515e-06),
    9: (-3.6699, -8.9224e-03, -1.6637e-02, 1.2962e-02, -6.9482e-03, 3.039e-03, -8.6525e-04, 1.4449e-04, -1.2734e-05, 4.5295e-07),
    10: (8.3506, 1.2663e-02, -6.1146e-03, -6.9742e-03, 6.2717e-03, -2.7962e-03, 7.4734e-04, -1.1982e-04, 1.0527e-05, -3.8476e-07),
    11: (10.506, -2.4973e-02, 2.2786e-02, -1.6994e-02, 6.5568e-03, -1.5881e-03, 2.4372e-04, -2.2595e-05, 1.1522e-06, -2.5046e-08),
    12: (-8.2202, -2.9523e-02, -4.4934e-04, 1.9148e-03, -1.5467e-03, 5.25e-04, -9.1038e-05, 8.7386e-06, -4.4588e-07, 9.479e-09),
    13: (-6.2594, -1.9729e-02, 3.4132e-03, -8.3608e-04, 1.7549e-04, -2.4751e-05, 2.1202e-06, -1.0808e-07, 3.0777e-09, -3.758e-11),
    14: (-30.0, -8.8994e-02, 3.6597e-02, -8.0871e-03, 1.0947e-03, -9.436e-05, 5.2087e-06, -1.786e-07, 3.4704e-09, -2.9273e-11),
    15: (-12.779, -4.6325e-02, 1.3767e-02, -2.4271e-03, 2.1934e-04, -6.2086e-06, -4.9352e-07, 4.8382e-08, -1.5731e-09, 1.8523e-11),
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
