"""US9513472B2/embodiment-1: zoom lens, 17 elements, 4.64 to 103.095 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d14, d23, d25, d27, d31
    1: (4.6399, 2.90063, 40.7907, 0.5, 32.7666, 1.5008, 4.7802, 2.684, 0.864168),
    2: (21.8698, 2.9002, None, 22.767, 5.2446, 14.2646, 5.2935, 1.9034, 0.873993),
    3: (103.095, 2.90012, None, 51.7865, 0.5, 6.7433, 18.1364, 0.8074, 0.842503),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, 5.35704e-05, 4.65344e-07, -7.25267e-09, 2.2211e-11, 8.30852e-15, 0.0),
    8: (0.0, 5.50272e-05, 3.09902e-07, 3.07019e-08, -2.86257e-10, -4.52816e-13, 0.0),
    16: (0.0, 3.488e-06, -1.42689e-06, 1.35938e-07, -3.63061e-09, 4.2087e-11, -1.53813e-16),
    17: (0.0, 2.92293e-05, -2.39842e-06, 2.21752e-07, -6.29904e-09, 7.24108e-11, -5.87135e-16),
    22: (0.0, -1.48035e-04, -4.24178e-07, 5.45212e-08, -1.39274e-09, 0.0, 0.0),
    23: (0.0, 2.14264e-05, -4.49634e-07, 4.61173e-08, -1.19672e-09, 0.0, 0.0),
    26: (0.0, -1.62288e-04, 6.30224e-06, -2.17877e-07, 4.94955e-10, 0.0, 0.0),
    27: (0.0, 2.3725e-04, 7.41232e-06, -4.10461e-07, 4.09234e-09, 0.0, 0.0),
    28: (0.0, 1.55938e-03, -4.44918e-05, 1.30805e-06, -1.79649e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d23, d25, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (80.3864, 1.4, (1.84666, 23.8)),  # 1
        (53.0873, 0.01, (1.56732, 42.8)),
        (53.0873, 5.9157, (1.497, 81.6)),
        (-427.7536, 0.15, None),
        (47.3115, 3.5449, (1.59282, 68.6)),  # 5
        (127.1777, d6, None),
        (1000.0, 0.7, (1.88202, 37.2)),
        (12.3851, 4.581, None),
        (-28.3905, 0.55, (1.7725, 49.6)),
        (12.3607, 0.01, (1.56732, 42.8)),  # 10
        (12.3607, 3.6797, (1.92286, 20.9)),
        (-51.9617, 1.2698, None),
        (-17.75, 0.55, (1.84666, 23.8)),
        (-36.3481, d14, None),
        (0.0, 1.0, None),  # 15: stop
        (14.091, 2.6306, (1.58332, 59.1)),
        (73.197, 2.4431, None),
        (14.3186, 4.2, (1.48749, 70.4)),
        (-14.3186, 0.01, (1.56732, 42.8)),
        (-14.3186, 0.8, (1.64769, 33.8)),  # 20
        (14.3186, 2.0317, None),
        (14.0569, 3.8069, (1.51776, 69.9)),
        (-20.2282, d23, None),
        (90.8839, 0.9956, (1.497, 81.6)),
        (14.5013, d25, None),  # 25
        (10.7551, 3.3, (1.51776, 69.9)),
        (-15.5641, d27, None),
        (-11.552, 0.8736, (1.5441, 56.1)),
        (20.7491, 1.0, None),
        (0.0, 0.78, (1.5168, 64.2)),  # 30
        (0.0, d31, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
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


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
