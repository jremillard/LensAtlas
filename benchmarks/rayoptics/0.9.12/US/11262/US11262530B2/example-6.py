"""US11262530B2/example-6: camera lens, 4 elements, 12 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 12 / 2.8
HALF_FIELD = 12.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1
    (2.6101, 1.309, (1.553, 71.68)),
    (21.689, 0.2171, None),
    (0.0, -0.1741, None),  # 4: stop
    (11.0124, 0.3, (1.661, 20.37)),  # 5
    (5.0186, 1.7098, None),
    (-13.0628, 0.3, (1.535, 55.66)),
    (7.2164, 0.7491, None),
    (0.0, 0.4116, (1.661, 20.37)),
    (0.0, 0.05, None),  # 10
    (10.8284, 0.3, (1.535, 55.66)),
    (13.1968, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 4.258, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.924316e-04, -1.684336e-04, -5.793915e-05, -2.45347e-06, 0.0, 0.0, 0.0),
    3: (0.0, -1.147623e-03, 1.461546e-03, -1.322531e-04, -1.703886e-05, -8.996783e-08, -2.6149e-08, 0.0),
    5: (0.0, -1.905004e-02, 1.736622e-02, -5.3495e-03, 9.817e-04, -9.245059e-05, 0.0, 0.0),
    6: (-6.08, -1.756461e-02, 2.976244e-02, -1.749609e-02, 8.391846e-03, -2.773491e-03, 5.313835e-04, -4.593963e-05),
    7: (0.0, -6.738738e-02, 4.100722e-02, 8.067919e-02, -1.399091e-01, 9.078331e-02, -2.749752e-02, 3.187747e-03),
    8: (0.0, -1.095502e-01, 1.631097e-01, -9.332872e-02, 1.638625e-02, 5.871895e-03, -1.844373e-03, 0.0),
    9: (0.0, -8.571128e-02, 7.132122e-02, -1.477621e-03, -5.887492e-02, 3.197182e-02, -5.106155e-03, 1.356969e-04),
    10: (0.0, -3.135403e-01, 5.43148e-01, -4.90797e-01, 2.262353e-01, -5.351967e-02, 5.329476e-03, -2.083138e-05),
    11: (0.0, -3.907639e-01, 6.41287e-01, -6.255188e-01, 3.673216e-01, -1.256184e-01, 2.301281e-02, -1.741061e-03),
    12: (-9.0, -8.21222e-02, 5.44033e-02, -4.64521e-02, 3.891956e-02, -1.81573e-02, 4.086032e-03, -3.517601e-04),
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
