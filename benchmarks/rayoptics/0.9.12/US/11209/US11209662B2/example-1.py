"""US11209662B2/example-1: camera lens, 9 elements, 23.707 mm, f/2.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 23.707 / 2.12
HALF_FIELD = 30.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.25016, 0.9, (1.78472, 25.68)),  # 1
    (23.95229, 5.38, None),
    (17.30507, 1.92, (1.83481, 42.72)),
    (69.1148, 0.8, None),
    (0.0, 7.5, None),  # 5: stop
    (-11.70192, 0.9, (1.92286, 18.9)),
    (-267.5631, 0.25, None),
    (-957.12915, 3.78, (2.001, 29.13)),
    (-14.26798, 0.2, None),
    (25.33378, 3.51, (1.77377, 47.17)),  # 10
    (522.71357, 3.44, None),
    (-8.11531, 1.49, (1.6935, 53.18)),
    (-8.63872, 0.52, None),
    (-68.06476, 2.41, (1.69895, 30.13)),
    (-33.33874, 2.84, None),  # 15
    (-16.18915, 1.1, (1.82115, 24.06)),
    (159.5412, 0.5, None),
    (109.18792, 2.09, (2.001, 29.13)),
    (0.0, 2.5, None),
    (0.0, 1.3, (1.5168, 64.2)),  # 20
    (0.0, 0.311789, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    10: (-1.0, -3.9833731e-04, 4.1596326e-04, -8.1807875e-05, -3.4486377e-05, 1.8406738e-05, -1.7093504e-06, -6.7955338e-07, 1.6623252e-07, 2.3916071e-09, -4.443747e-09, 3.1032405e-10, 5.0068234e-11, -6.8210069e-12, -1.4835636e-13, 5.6165184e-14, -1.2131524e-15, -1.7053253e-16, 7.4268618e-18),
    11: (-1.0, -4.6818181e-04, 5.7542796e-04, -1.3197868e-04, -7.094409e-06, 7.7042688e-06, -9.0712684e-07, -9.2945306e-08, 2.9087983e-08, -1.9402948e-09, -1.7023942e-10, 5.2164123e-11, -3.9193369e-12, -2.9128246e-13, 5.9057021e-14, -1.2477036e-15, -2.1811209e-16, 1.1787594e-17, -9.767936e-20),
    12: (-1.0, -3.1142286e-04, 2.2350938e-03, -5.2850919e-04, -3.2918743e-05, 3.8552327e-05, -2.2328332e-06, -1.2314991e-06, 1.2947987e-07, 2.1975456e-08, -3.0493378e-09, -2.3413982e-10, 3.9723899e-11, 1.5048213e-12, -3.0228728e-13, -5.4967256e-15, 1.270362e-15, 9.2990381e-18, -2.3219033e-18),
    13: (-1.0, -3.4195295e-04, 2.415361e-03, -6.5449268e-04, -1.3340682e-05, 4.243139e-05, -3.6104163e-06, -1.1981565e-06, 1.6420913e-07, 1.8460565e-08, -3.4450163e-09, -1.5823528e-10, 4.0229621e-11, 8.007881e-13, -2.828877e-13, -1.7454987e-15, 1.0753843e-15, 2.2370817e-18, -1.8376402e-18),
    16: (-1.0, -4.3063658e-03, 1.534267e-03, -1.7303681e-04, -2.8729549e-05, 1.5042998e-05, -1.803469e-06, -2.4265182e-07, 8.2218458e-08, -3.0018118e-09, -1.2904883e-09, 1.4390975e-10, 6.2562404e-12, -1.6261458e-12, 1.6228762e-14, 8.8266973e-15, -3.3342061e-16, -1.5554742e-17, 8.1553202e-19),
    17: (-1.0, -4.1304319e-03, 6.8085769e-04, 9.2160698e-05, -3.6696711e-05, 2.846325e-06, 1.7513732e-07, -1.069947e-07, 2.1367836e-08, -2.6175713e-10, -4.493457e-10, 3.4711659e-11, 4.1584168e-12, -5.7426998e-13, -2.4546756e-15, 2.7564294e-15, -5.6800312e-17, -5.7133904e-18, 2.0906891e-19),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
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
# From surface 19, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[18:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
