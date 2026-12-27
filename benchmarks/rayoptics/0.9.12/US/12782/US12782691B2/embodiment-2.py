"""US12782691B2/embodiment-2: miniature camera lens, 6 elements, 3.003 mm, f/2.49. RayOptics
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
EPD = 3.003 / 2.49
HALF_FIELD = 36.425

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.027, None),  # 1: stop
    (520.032, 0.141, (1.5584, 54.16)),
    (2.587, 0.084, None),
    (2.171, 1.031, (1.6635, 20.95)),
    (1.366, 0.012, None),  # 5
    (1.333, 0.499, (1.5444, 51.24)),
    (7.982, 0.178, None),
    (2.505, 2.557, (1.9, 40)),
    (0.0, 0.08, None),
    (7.915, 0.228, (1.6499, 21.26)),  # 10
    (3.941, 0.034, None),
    (0.908, 0.374, (1.5444, 55.81)),
    (0.838, 0.424, None),
    (0.0, 0.11, (1.52, 64.2)),
    (0.0, 0.566, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (665120.0, 4.3593e-01, -3.8671e-01, -5.0259e-01, 1.0651e+01, -5.2544e+01, 1.4794e+02, -2.4676e+02, 2.1468e+02, -6.3889e+01),
    3: (-36.491, 4.997e-01, -4.7121e-01, 8.1972e-02, 1.7634e+01, -1.3555e+02, 5.5746e+02, -1.3347e+03, 1.7062e+03, -8.406e+02),
    4: (-16.973, -4.7206e-02, 2.439e-01, -5.4805e+00, 5.2869e+01, -2.9432e+02, 1.0093e+03, -2.1093e+03, 2.4297e+03, -1.1422e+03),
    5: (-6.3305, -2.3044e-01, 1.6888e+00, -9.263e+00, 3.2916e+01, -7.8011e+01, 1.214e+02, -1.1788e+02, 6.386e+01, -1.4541e+01),
    6: (-10.375, -1.4793e-01, 1.6838e+00, -9.0728e+00, 3.0913e+01, -7.0222e+01, 1.0448e+02, -9.6415e+01, 4.9505e+01, -1.0702e+01),
    7: (-721.19, -3.6025e-01, 3.6714e-02, 1.286e+00, -5.7538e+00, 1.3458e+01, -1.8758e+01, 1.5436e+01, -6.7675e+00, 1.2107e+00),
    8: (-22.47, -4.624e-02, -2.648e-03, -3.9408e-02, 1.1325e-01, -1.8775e-01, 1.2303e-01, 3.391e-02, -7.8093e-02, 2.6303e-02),
    10: (-205.47, 7.2349e-01, -1.5369e+00, 1.8758e+00, -1.6776e+00, 1.1442e+00, -5.7554e-01, 1.9596e-01, -3.9539e-02, 3.5255e-03),
    11: (3.2411, 8.967e-01, -1.9342e+00, 2.1355e+00, -1.4948e+00, 6.9625e-01, -2.1863e-01, 4.5163e-02, -5.6073e-03, 3.1851e-04),
    12: (-1.7408, -1.2768e-01, -2.4242e-03, -1.8904e-01, 4.0173e-01, -3.5191e-01, 1.6473e-01, -4.3022e-02, 5.9006e-03, -3.3038e-04),
    13: (-4.8965, 1.6036e-01, -5.1154e-01, 6.2308e-01, -4.5503e-01, 2.1274e-01, -6.4715e-02, 1.2485e-02, -1.391e-03, 6.8016e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
