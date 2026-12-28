"""US8531774B2/example-2: viewfinder eyepiece, 3 lenses, 25.6 to 25.8 mm. RayOptics 0.9.12."""

import json
import math

import numpy as np
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError
from scipy.optimize import brentq

WAVELENGTH = 587.5618  # nm
DISPLAY = 6  # largest height
STOP = 11

POSITIONS = {  # d4, d6
    "minus1": (16.30199, 1.09722),
    "plus1": (15.58175, 1.81746),
    "minus3": (17.00795, 0.39126),
}

ASPHERES = {  # surface: K, A4, A6 and so on
    4: (0, -1.7492e-05, 1.4131e-06, -1.2801e-08),
    5: (0.1, 8.4385e-04, -8.5325e-06, 6.2522e-08, -7.731e-10),
    6: (3.3033, 5.9983e-04, -6.8893e-06),
    7: (1.5701, -7.0983e-05, 2.444e-07),
    8: (-1.1551, 8.0714e-05, -1.4121e-06, 2.0254e-08),
}


def rows(d4, d6):
    """Surfaces 1 to 11: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 1.2, (1.51633, 64.14)),  # 1: display
        (0.0, 5.2284, None),
        (100.0162, 3.8106, (1.5311, 55.91)),
        (-16.2113, d4, None),
        (-9.2408, 1.2275, (1.58423, 30.49)),  # 5
        (-29.8584, d6, None),
        (18.6248, 4.7108, (1.5311, 55.91)),
        (-16.0712, 0.5, None),
        (0.0, 1, (1.51633, 64.14)),
        (0.0, 10.63, None),  # 10
        (0.0, 0, None),  # 11: stop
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
for element, first in enumerate((3, 5, 7), start=1):
    front, (radius, _, _) = table[first - 1 : first + 1]
    single = build([front, (radius, 0.0, None)], first, 1, 1e10)
    out[f"f_element{element}"] = first_order(single).efl
print(json.dumps(out))
