"""Miniature camera lens, 5 elements, 3.2 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (0.386387, -0.06457833, 0.4821356, -1.718082, 1.734358, 4.214306, -11.02765, 1.368431, 15.65168, -13.95436, 15.4272, -28.7204, 7.928188, 22.30789, -13.81972),
    2: (3.588716, -0.06803729, 0.3225744, -0.9289882, -2.228074, 18.84227, -57.05141, 113.4952, -169.0793, 162.7435, -27.99958, -155.6444, 204.2095, -108.8136, 21.99825),
    3: (-44.22011, 0.02891318, -0.6090606, 3.052842, -12.12492, 27.60156, -35.09303, 17.42545, 7.366352, -14.51128, 18.98899, -20.43438, -3.416457, 21.4824, -10.14697),
    4: (-14.08578, -0.002961487, -0.2245496, 1.235228, -3.743952, 5.526469, -2.432803, -2.155623, -1.569893, 8.514541, -6.851859, 2.231879, -6.466235, 7.349081, -2.442955),
    5: (-5.143224, -0.03893483, -0.04966641, -0.4035351, 1.18367, -0.4980911, -1.716987, 1.937701, 0.113176, -0.5292612, -0.05532162, -0.9227178, 1.485446, -0.6345505, 0.05369213),
    6: (-78.94206, 0.02512699, -0.3591691, 0.9295737, -1.843525, 1.117643, 2.439834, -4.771273, 2.042221, 0.07413582, 1.944219, -2.4865, 0.171139, 0.8393405, -0.2942106),
    7: (-6.569642, 0.02254917, -0.33095, 0.2740731, 0.20114, -0.3810638, 0.08391856, 0.07967757, 0.05539075, -0.1840841, 0.06915224, 0.01225485, 0.06236963, -0.06843105, 0.0173064),
    8: (-4.522487, 0.02633236, -0.237279, 0.2333719, 0.2593124, -0.950321, 1.507864, -1.223185, 0.3227248, 0.2623413, -0.3061973, 0.1567133, -0.04959468, 0.009516284, -0.0008358873),
    9: (-26.32047, 0.06115955, -0.449923, 0.4055112, 0.0697859, -0.1920139, -0.2166409, 0.3384509, -0.04893265, -0.08679099, 0.03526845, -0.00407146, 0.003657348, -0.002013286, 0.000285255),
    10: (-7.096793, 0.1217545, -0.4307528, 0.4343132, -0.2287921, 0.04823879, 0.0531654, -0.1164915, 0.107876, -0.04341334, -0.003609262, 0.01147373, -0.005087963, 0.001043373, -8.762424e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6244, 0.5495, 1.533914),  # 1
    (4.8707, 0.2234, None),
    (5.2299, 0.35, 1.633506),
    (2.4802, 0.194, None),
    (3.8698, 0.4337, 1.533914),  # 5
    (3.1263, 0.1608, None),
    (4.0067, 0.7275, 1.533914),
    (-0.9617, 0.1724, None),
    (-9.7162, 0.4281, 1.533914),
    (0.9668, 0.5247, None),  # 10
    (0.0, 0.11, 1.51633),
    (0.0, 0.429466, None),  # 12
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
