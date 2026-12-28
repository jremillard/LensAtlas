"""US9488801B1/embodiment-4: miniature camera lens, 4 elements, 3.507 mm, f/2.23. RayOptics 0.9.12.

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
EPD = 3.507 / 2.23
HALF_FIELD = 39.4017

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.563847, 0.766, (1.515, 56.55)),  # 1: stop
    (-90.0, 0.044, None),
    (12.459639, 0.29, (1.642, 22.46)),
    (3.673547, 0.489, None),
    (-3.190597, 0.997, (1.544, 56.09)),  # 5
    (-0.784372, 0.03, None),
    (90.0, 0.508, (1.515, 56.55)),
    (0.785546, 0.286, None),
    (0.0, 0.21, (1.517, 64.13)),
    (0.0, 0.82, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.1856652, -1.016637e-02, -8.714509e-02, 2.635062e-01, -6.736484e-01, 8.317448e-01, -5.558668e-01, 1.073077e-01, 0.0, 0.0),
    2: (-1063.089, -2.210979e-01, 1.047406e-01, -2.491387e-01, 3.830277e-01, -1.203248e-01, -2.062173e-01, 8.919934e-02, 0.0, 0.0),
    3: (-881.7809, -1.159616e-01, 1.32954e-01, -1.161372e+00, 4.83271e+00, -1.084333e+01, 1.5157e+01, -1.284873e+01, 5.909368e+00, -1.119378e+00),
    4: (6.226942, 3.164265e-02, -2.254061e-02, 6.987919e-02, -2.924418e-02, 3.157249e-02, 1.126484e-02, -6.62892e-03, 0.0, 0.0),
    5: (8.29987, 1.764761e-02, 9.37259e-02, -1.025491e+00, 3.457054e+00, -6.799722e+00, 8.510945e+00, -6.472109e+00, 2.681047e+00, -4.619522e-01),
    6: (-6.012735, -5.054495e-01, 1.386596e+00, -3.19657e+00, 5.005168e+00, -5.185228e+00, 3.492638e+00, -1.451828e+00, 3.354745e-01, -3.28494e-02),
    7: (-60.81157, -1.415905e-01, -4.120596e-02, 1.001778e-01, -4.767279e-02, 1.062763e-02, -1.169314e-03, 5.045912e-05, 0.0, 0.0),
    8: (-5.8866, -1.06951e-01, 4.814001e-02, -1.667447e-02, 4.031905e-03, -6.770646e-04, 7.190984e-05, -3.601511e-06, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7}  # number: front surface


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
