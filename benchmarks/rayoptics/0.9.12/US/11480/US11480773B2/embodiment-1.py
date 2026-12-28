"""US11480773B2/embodiment-1: miniature camera lens, 5 elements, 3.681 mm, f/2.25. RayOptics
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
EPD = 3.681 / 2.25
HALF_FIELD = 40.005

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.231, None),  # 1: stop
    (1.304, 0.532, (1.5444, 55.82)),
    (6.96, 0.09, None),
    (-42.467, 0.23, (1.6613, 20.37)),
    (4.896, 0.247, None),  # 5
    (8.422, 0.4, (1.6613, 20.37)),
    (8.813, 0.488, None),
    (-5.23, 0.645, (1.5444, 55.82)),
    (-1.014, 0.195, None),
    (-6.247, 0.391, (1.5444, 55.82)),  # 10
    (1.171, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.611, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.18817, -4.1581e-02, 4.0679e-01, -2.4008e+00, 7.2502e+00, -1.246e+01, 1.1027e+01, -4.0258e+00),
    3: (-2.6727, -1.7908e-01, 6.7376e-01, -3.6685e+00, 1.2673e+01, -2.5059e+01, 2.5451e+01, -1.0425e+01),
    4: (71.034, -9.8509e-02, 6.3615e-01, -8.9234e-01, 1.1769e+00, -1.2464e+00, 8.1813e-01, -1.5232e-01),
    5: (34.248, -1.4183e-01, 1.5683e+00, -7.2804e+00, 2.3852e+01, -4.4961e+01, 4.4564e+01, -1.7975e+01),
    6: (-12.93, -2.859e-01, 6.6172e-01, -3.9679e+00, 1.4727e+01, -3.115e+01, 3.4653e+01, -1.5848e+01),
    7: (54.789, -1.3298e-01, -1.3786e-01, 5.2093e-01, -8.6492e-01, 7.8151e-01, -3.2305e-01, 3.9431e-02),
    8: (8.7548, -7.5823e-04, -4.0906e-02, 2.5713e-02, -1.2914e-02, 1.6123e-02, -7.6986e-03, 1.1641e-03),
    9: (-0.96195, 3.5422e-01, -4.6759e-01, 4.3385e-01, -2.2902e-01, 6.8481e-02, -1.0873e-02, 7.1335e-04),
    10: (4.47, -3.0305e-02, -1.4613e-01, 1.9201e-01, -1.0531e-01, 3.0182e-02, -4.4288e-03, 2.6278e-04),
    11: (-7.3539, -1.1156e-01, 5.5868e-02, -2.2055e-02, 5.9575e-03, -1.0381e-03, 9.953e-05, -3.8577e-06),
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
