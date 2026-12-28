"""US8531774B2/example-8: viewfinder eyepiece, 3 lenses, 24.0 to 25.4 mm. RayOptics 0.9.12."""

import json
import math

import numpy as np
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError
from scipy.optimize import brentq

WAVELENGTH = 587.5618  # nm
DISPLAY = 6.6  # largest height
STOP = 13

POSITIONS = {  # d6, d8
    "minus1": (2.89086, 0.67841),
    "plus1": (2.5179, 1.05138),
    "minus3": (3.26602, 0.30326),
}

ASPHERES = {  # surface: K, A4, A6 and so on
    4: (0, 7.4613e-05, -1.2842e-06),
    7: (0.1548, 1.9589e-04, -6.7688e-06, 4.2887e-08, 1.2388e-09),
    8: (0, -3.0889e-05, -3.3612e-06, 4.7873e-08),
    9: (0.4191, -3.3388e-04, 2.673e-06, -9.3189e-09),
    10: (-1.2504, 5.2741e-06, 3.2098e-07, 1.2267e-08),
}


def rows(d6, d8):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 2.2, (1.51633, 64.14)),  # 1: display
        (0.0, 2.1695, None),
        (-28.3727, 2.9929, (1.5311, 55.91)),
        (-13.371, 0.3, None),
        (0.0, 14.3, (1.5168, 64.2)),  # 5
        (0.0, d6, None),
        (-10.3792, 1.9513, (1.58423, 30.49)),
        (54.4116, d8, None),
        (12.6148, 6, (1.5311, 55.91)),
        (-11.7019, 0.5, None),  # 10
        (0.0, 1, (1.51633, 64.14)),
        (0.0, 10.63, None),
        (0.0, 0, None),  # 13: stop
    ]


def build(table, first=1, stop=STOP, object_distance=0.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    if object_distance:
        osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=1.0)
        osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0])
    else:
        osp["pupil"] = PupilSpec(osp, key=["object", "NA"], value=0.1)
        osp["fov"] = FieldSpec(osp, key=["object", "height"], value=DISPLAY, flds=[0.0, DISPLAY])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = object_distance
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == stop:
            sm.set_stop()
        if number + first - 1 in ASPHERES:
            conic, *terms = ASPHERES[number + first - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


def eye_angle(opm):
    """Full angle of the ray from the display edge through the center of the stop."""

    def launch(slope):
        direction = np.array([0.0, slope, 1.0]) / math.hypot(slope, 1.0)
        start = np.array([0.0, DISPLAY, 0.0])
        try:
            return trace.trace(opm["seq_model"], start, direction, WAVELENGTH)[0]
        except TraceError:
            return None

    def miss(slope):
        ray = launch(slope)
        return ray[STOP][0][1] if ray else math.nan

    # Look for a change of sign, starting at the ray parallel to the axis.
    slopes = sorted(np.linspace(-0.5, 0.5, 201), key=abs)
    for slope in slopes:
        low, high = miss(slope), miss(slope + 0.005)
        if low * high <= 0:
            direction = launch(brentq(miss, slope, slope + 0.005))[STOP][1]
            return 2 * math.degrees(math.atan2(abs(direction[1]), direction[2]))
    return math.nan  # no such ray


out = {}
for name, spaces in POSITIONS.items():
    opm = build(rows(*spaces))
    out[f"f_{name}"] = first_order(opm).efl
    height, slope = opm["analysis_results"]["parax_data"].ax_ray[STOP][:2]
    out[f"dioptre_{name}"] = -1000 * slope / height
    out[f"angle_{name}"] = eye_angle(opm)

table = rows(*POSITIONS["minus1"])
for element, first in enumerate((3, 7, 9), start=1):
    front, (radius, _, _) = table[first - 1 : first + 1]
    single = build([front, (radius, 0.0, None)], first, 1, 1e10)
    out[f"f_element{element}"] = first_order(single).efl
print(json.dumps(out))
