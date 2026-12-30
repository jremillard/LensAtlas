"""Miniature camera lens, 5 elements, f/1.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 1
EPD = 0.36  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.26697, -0.0028425, 0.0025939, -0.008461, 0.011213, -0.0086735, 0.0039661, -0.0010707, 0.00015543, -9.3896e-06),
    2: (46.003, -0.21076, 0.50626, -0.70776, 0.61111, -0.33581, 0.11754, -0.025367, 0.0030764, -0.00016038),
    3: (11.489, -0.178, 0.46791, -0.70559, 0.66317, -0.39747, 0.15203, -0.035894, 0.0047651, -0.00027209),
    4: (-0.26399, 0.0086805, 0.01334, -0.017078, 0.020826, -0.015208, 0.0076622, -0.0025459, 0.00053274, -5.3953e-05),
    5: (99.0, 0.0021134, -0.0053539, 0.012828, -0.011374, 0.0042896, 0.0011281, -0.0016162, 0.00055112, -6.6189e-05),
    6: (-99.0, -0.011926, 0.013596, -0.027596, 0.031893, -0.02342, 0.010735, -0.0029849, 0.00045426, -2.8859e-05),
    7: (-98.969, -0.030234, -0.042082, 0.13696, -0.24341, 0.24977, -0.15685, 0.059165, -0.012316, 0.0010833),
    8: (-98.881, -0.094802, 0.09095, -0.11739, 0.10199, -0.056517, 0.01935, -0.0039152, 0.00042214, -1.8202e-05),
    9: (2.7658, -0.18264, 0.11925, -0.11974, 0.095565, -0.050654, 0.016951, -0.0034058, 0.00037187, -1.6813e-05),
    10: (-0.9782, -0.12468, 0.053263, -0.019192, 0.004914, -0.00084738, 9.585e-05, -6.8125e-06, 2.7527e-07, -4.807e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.492, 1.081, 1.5444),  # 1
    (18.344, 0.005, None),
    (12.061, 0.383, 1.67),
    (6.555, 0.458, None),
    (231.335, 1.259, 1.5444),  # 5
    (-67.162, 0.823, None),
    (-23.447, 1.0, 1.5444),
    (-34.104, 0.498, None),
    (16.188, 0.997, 1.5346),
    (2.703, 0.462, None),  # 10
    (0.0, 0.21, 1.5168),
    (0.0, 0.521, None),  # 12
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
