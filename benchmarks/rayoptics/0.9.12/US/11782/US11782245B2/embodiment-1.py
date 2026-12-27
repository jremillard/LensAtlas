"""US11782245B2/embodiment-1: miniature camera lens, 5 elements, 3.773 mm, f/1.65. RayOptics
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
EPD = 3.773 / 1.65
HALF_FIELD = 39.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.512, None),  # 1: stop
    (1.496, 0.694, (1.5357, 74.64)),
    (4.481, 0.192, None),
    (7.019, 0.22, (1.67, 19.39)),
    (4.174, 0.395, None),  # 5
    (159.315, 0.4, (1.5444, 55.82)),
    (75.742, 0.38, None),
    (232.5, 0.609, (1.5444, 55.82)),
    (-1.792, 0.384, None),
    (4.771, 0.334, (1.5438, 56.03)),  # 10
    (1.043, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.472, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.080037, -1.0442e-02, 5.8243e-02, -2.5272e-01, 6.8558e-01, -1.1905e+00, 1.322e+00, -9.1118e-01, 3.5558e-01, -6.0603e-02),
    3: (-21.501, 2.2926e-03, -1.4434e-01, 8.6921e-01, -2.9904e+00, 6.2752e+00, -8.1634e+00, 6.4131e+00, -2.7876e+00, 5.1424e-01),
    4: (26.177, -1.2679e-01, 2.3162e-01, -8.9274e-01, 3.3422e+00, -7.7215e+00, 1.1066e+01, -9.6594e+00, 4.7071e+00, -9.8081e-01),
    5: (11.628, -9.6267e-02, 2.0826e-01, -7.5839e-01, 3.4496e+00, -9.6072e+00, 1.6685e+01, -1.7573e+01, 1.0232e+01, -2.495e+00),
    6: (23.207, -1.7233e-01, -6.7851e-02, 9.2578e-01, -5.3816e+00, 1.6685e+01, -3.0726e+01, 3.3303e+01, -1.9643e+01, 4.8613e+00),
    7: (37.527, -1.4241e-01, -5.8507e-02, 2.0774e-01, -6.33e-01, 1.1199e+00, -1.2925e+00, 9.6471e-01, -4.2438e-01, 8.3244e-02),
    8: (-99.0, -4.0803e-02, 2.8558e-02, -2.686e-01, 5.8009e-01, -7.4604e-01, 5.5464e-01, -2.368e-01, 5.4958e-02, -5.4147e-03),
    9: (-2.0145, -7.9817e-02, 2.2656e-01, -5.0343e-01, 7.1475e-01, -6.5173e-01, 3.6156e-01, -1.1613e-01, 1.9796e-02, -1.3858e-03),
    10: (-397.81, -5.7019e-01, 6.1838e-01, -4.3949e-01, 2.0925e-01, -6.4611e-02, 1.274e-02, -1.5508e-03, 1.0637e-04, -3.149e-06),
    11: (-8.5762, -2.2063e-01, 2.0292e-01, -1.2464e-01, 5.0431e-02, -1.3508e-02, 2.3387e-03, -2.4885e-04, 1.4705e-05, -3.6825e-07),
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
