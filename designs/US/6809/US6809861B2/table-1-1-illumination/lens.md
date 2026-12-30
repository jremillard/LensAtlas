# Zoom illuminator for a fluorescence stereo microscope, 10 elements, 5.14 to 77.81 mm

- lens: US6809861B2/table-1-1-illumination
- source: US6809861B2
- example: Table 1-1, surfaces 16 to 42, in text.md
- type: microscope illuminator
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.14 to 77.81
- wavelength_um: 0.48
- reading: AI

## Description

The zoom illumination of a fluorescence stereo microscope by Olympus Corporation, from the patent
"Optical apparatus". It throws the light of an arc lamp through the objective on the sample and
follows the magnification of the microscope. The focal length is 5.14 to 77.81 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 480 nm, the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d3 | d7 | d27 |
|---|---|---|---|---|
| 1 | 5.14 | 43.12143 | 120.32981 | 15.37539 |
| 2 | 40.76 | 124.52958 | 38.92167 | 16.93431 |
| 3 | 77.81 | 154.62861 | 8.82263 | 17.23433 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.644 | 4 | 1.49267 / 70.23 | element 1 |
| 2 | infinity | 24.7 | air |  |
| 3 | infinity | d3 | air | mirror in the patent |
| 4 | infinity | 5 | 1.49267 / 70.23 | element 2 |
| 5 | -53.984 | 2 | air |  |
| 6 | 53.984 | 5 | 1.49267 / 70.23 | element 3 |
| 7 | infinity | d7 | air |  |
| 8 | infinity | 6 | 1.52955 / 59.89 |  |
| 9 | infinity | 8 | air |  |
| 10 | infinity | 3.5 | 1.49267 / 70.23 | element 4 |
| 11 | -17.93 | 28 | air |  |
| 12 | 37.291 | 3.5 | 1.49267 / 70.23 | element 5 |
| 13 | -51.881 | 68.688 | air |  |
| 14 | -28.981 | 6 | 1.52236 / 64.14 | element 6 |
| 15 | -20.981 | 8.7 | air |  |
| 16 | infinity | 4 | 1.52967 / 69 |  |
| 17 | infinity | 0.6 | air |  |
| 18 | infinity | 4 | 1.52967 / 69 |  |
| 19 | infinity | 8 | air |  |
| 20 | -30.1125 | 3 | 1.61799 / 39.29 | element 7 |
| 21 | 57.8565 | 3.5 | air |  |
| 22 | 112.8286 | 15.9968 | 1.52802 / 64.14 | element 8 |
| 23 | -29.8272 | 0.3 | air |  |
| 24 | 33.6183 | 9.6778 | 1.49752 / 70.23 | element 9 |
| 25 | 76.0179 | 0.2 | air |  |
| 26 | 17.5066 | 12.9515 | 1.80953 / 50 | element 10, asphere |
| 27 | 47.0729 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 26 | -0.3326 | -4.0808e-06 | 2.5421e-08 | -5.4149e-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.14 | mm | 0.0206 | printed | lens table of Table 1-2 in text.md |
| f_2 | focal length | position 2 | 40.76 | mm | 0.163 | printed | lens table of Table 1-2 in text.md |
| f_3 | focal length | position 3 | 77.81 | mm | 0.311 | printed | lens table of Table 1-2 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the sample to the lamp, against the light. Surface 1 here is surface 16 of the
  patent.
- The lamp stands 14.2 mm behind the last surface. The table ends there with a plane, surface 43.
- Table 1-1 has the objective in front of these lenses, see table-1-1-objective. The two axes are 15
  mm apart. The light goes from one to the other over a prism, and their distance d1 of 38.4 to
  142.4 mm has no influence on the focal length printed here.
- The table was read by an AI from the text of the patent and traced before it was taken.
