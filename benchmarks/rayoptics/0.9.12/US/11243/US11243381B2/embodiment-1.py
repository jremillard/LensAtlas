"""US11243381B2/embodiment-1: miniature camera lens, 6 elements, 3.608 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 3.608 / 2.4
HALF_FIELD = 41.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.139, None),  # 1: stop
    (1.613, 0.25, (1.5439, 55.95)),
    (1.713, 0.03, None),
    (1.511, 0.406, (1.5439, 55.95)),
    (5.515, 0.209, None),  # 5
    (-4.667, 0.394, (1.5439, 55.95)),
    (-1.43, 0.132, None),
    (-1.215, 0.333, (1.6713, 19.24)),
    (-2.323, 0.417, None),
    (-5.187, 0.518, (1.6713, 19.24)),  # 10
    (-1.824, 0.408, None),
    (-3.01, 0.3, (1.615, 25.92)),
    (2.324, 0.06, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.69, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (2.5167, -1.2649e-01, 7.3704e-03, -3.3609e-01, 1.2904e-01, -1.5405e-02, 2.667e-01, -8.2431e-01, 0.0, 0.0),
    3: (0.0, -1.6903e-01, 1.501e-01, -2.5527e-01, 1.8505e-01, -8.8772e-03, -3.8214e-04, -1.0794e-03, 0.0, 0.0),
    4: (0.0, -1.3128e-01, 1.1569e-01, -5.5479e-02, 4.3959e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -8.3602e-02, 1.4578e-01, -8.981e-01, 1.783e+00, -1.478e+00, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -1.6538e-01, 3.4371e-01, -9.3302e-01, 4.9985e-01, 1.9697e+00, -3.0884e+00, 0.0, 0.0, 0.0),
    7: (0.33182, 2.4694e-01, -6.4847e-01, 1.7828e+00, -3.1852e+00, 2.785e+00, -1.2086e+00, 0.0, 0.0, 0.0),
    8: (0.73198, 6.4738e-01, -2.2123e+00, 5.673e+00, -8.6947e+00, 6.4875e+00, -1.4504e+00, 0.0, 0.0, 0.0),
    9: (0.0, 3.4905e-01, -1.1283e+00, 1.3683e+00, -1.3379e-01, -1.6798e+00, 1.7835e+00, -5.3957e-01, 0.0, 0.0),
    10: (0.0, 2.3386e-01, -2.8234e-01, -1.3071e+00, 5.1675e+00, -9.7561e+00, 1.087e+01, -7.2595e+00, 2.6582e+00, -4.0393e-01),
    11: (0.30449, 2.6582e-01, -2.3283e-01, -2.2877e-01, 6.6685e-01, -6.5682e-01, 3.3071e-01, -8.1533e-02, 7.0108e-03, 2.4459e-04),
    12: (0.0, -1.8671e-01, -1.1234e-01, 2.1603e-01, -1.1803e-01, 3.4832e-02, -5.8853e-03, 5.1424e-04, -1.8791e-05, 4.5929e-07),
    13: (-0.44886, -3.4891e-01, 2.2902e-01, -1.1309e-01, 3.9836e-02, -9.7296e-03, 1.5505e-03, -1.5175e-04, 8.491e-06, -2.1923e-07),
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
