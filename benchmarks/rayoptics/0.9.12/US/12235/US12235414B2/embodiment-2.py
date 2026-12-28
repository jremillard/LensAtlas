"""US12235414B2/embodiment-2: miniature camera lens, 5 elements, 6.659 mm, f/1.66. RayOptics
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
EPD = 6.659 / 1.66
HALF_FIELD = 16.865

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.715, None),  # 1: stop
    (2.706, 2.071, (1.5444, 55.82)),
    (-29.719, 0.06, None),
    (13.606, 0.599, (1.6701, 19.39)),
    (4.093, 1.265, None),  # 5
    (1.463, 0.253, (1.5444, 55.82)),
    (1.323, 0.961, None),
    (21.129, 0.583, (1.6701, 19.39)),
    (-14.039, 0.245, None),
    (-5.552, 0.25, (1.5444, 55.82)),  # 10
    (21.137, 0.104, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.579, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.45623, 9.7315e-04, 6.4675e-04, -1.7363e-03, 1.5192e-03, -8.0512e-04, 2.5745e-04, -4.9629e-05, 5.225e-06, -2.297e-07),
    3: (160.06, -2.6519e-02, 7.0786e-03, 2.4429e-03, -4.0584e-03, 2.3105e-03, -7.496e-04, 1.4145e-04, -1.3958e-05, 5.1664e-07),
    4: (34.423, -3.1994e-02, 2.9357e-03, 1.8947e-02, -2.2258e-02, 1.3465e-02, -4.8397e-03, 1.0648e-03, -1.3723e-04, 8.2476e-06),
    5: (2.8998, -1.135e-02, -3.7068e-03, 2.167e-02, -2.6378e-02, 2.1056e-02, -1.345e-02, 6.8065e-03, -2.1163e-03, 2.7913e-04),
    6: (-5.1049, 1.6438e-01, -2.196e-01, 2.8207e-01, -3.6096e-01, 3.7119e-01, -2.6898e-01, 1.239e-01, -3.2328e-02, 3.6283e-03),
    7: (-6.4083, 2.9707e-01, -4.7002e-01, 6.8583e-01, -8.7516e-01, 8.5549e-01, -5.7955e-01, 2.4881e-01, -6.0209e-02, 6.2281e-03),
    8: (126.92, -3.5798e-02, -5.6889e-02, 1.3868e-01, -2.7161e-01, 3.2255e-01, -2.3234e-01, 9.7689e-02, -2.1579e-02, 1.8992e-03),
    9: (-22.459, -6.6025e-02, 2.949e-02, -1.5689e-02, -5.4985e-03, 1.57e-02, -1.2443e-02, 4.6476e-03, -7.6558e-04, 3.9412e-05),
    10: (-57.166, -1.7763e-01, 2.0343e-01, -1.3237e-01, 7.8997e-02, -4.6691e-02, 1.9725e-02, -4.981e-03, 6.7258e-04, -3.7367e-05),
    11: (96.413, -1.0939e-01, 8.1761e-02, -4.4286e-03, -4.2095e-02, 3.7532e-02, -1.6968e-02, 4.3921e-03, -6.1539e-04, 3.6207e-05),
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
